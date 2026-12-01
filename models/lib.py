from dlt import source
import duckdb
import pandas as pd
from typing import Dict, Literal, TypedDict

def fetch_raw_data(table_name: str, con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    return con.execute(f"SELECT * FROM notion_data.{table_name}").fetchdf()

def fetch_and_rename(
    table_name: str, columns: Dict[str, str], con: duckdb.DuckDBPyConnection
) -> pd.DataFrame:
    return (
        con.execute(f"SELECT * FROM notion_data.{table_name}")
        .fetchdf()
        .rename(columns=columns)
    ).loc[
        :,
        list(columns.values()),
    ]

def fetch_property(
    source_df: pd.DataFrame,
    property_df: pd.DataFrame,
    property_columnn_mapping: dict[str, str],
):
    property_df = property_df.rename(columns=property_columnn_mapping, errors="raise").loc[:, ["_dlt_parent_id"] + list(property_columnn_mapping.values())]
    df = source_df.merge(
        property_df,
        left_on=["_dlt_id"],
        right_on=["_dlt_parent_id"],
        how="left",
    )
    
    return df.loc[:, source_df.columns.tolist() + list(property_columnn_mapping.values())]

def fetch_relation(
    source_df: pd.DataFrame,
    mapping_df: pd.DataFrame,
    relation_df: pd.DataFrame,
):

    relation_df = relation_df.loc[:, [col for col in relation_df.columns if col not in ("_dlt_id",)]]
    mapping_df = mapping_df.merge(
        relation_df,
        on="id",
        how="left",
    )

    df = source_df.merge(
        mapping_df,
        left_on="_dlt_id",
        right_on="_dlt_parent_id",
        suffixes=("", "_mapping"),
        how="left"
    )


    relation_df = relation_df.loc[:, [col for col in relation_df.columns if col != 'id']]
    return df.loc[:, source_df.columns.tolist() + relation_df.columns.tolist()]

class AdditionalProperties(TypedDict):
    name: str
    columns_mapping: dict[str, str]

def build_enriched_object(con: duckdb.DuckDBPyConnection, main_duckdb_table: str, column_mapping: dict[str, str], additional_properties: list[AdditionalProperties]) -> pd.DataFrame:
    df = fetch_raw_data(main_duckdb_table, con)

    df = df.rename(columns=column_mapping).loc[:, ["id", "_dlt_id"] + list(column_mapping.values())]

    for property in additional_properties:
        property_table = f"{main_duckdb_table}__properties__{property['name']}"
        df_property = fetch_raw_data(property_table, con)

        df = fetch_property(
            df,
            df_property,
            property['columns_mapping'],
        )
    additional_columns = [col for prop in additional_properties for col in prop['columns_mapping'].values()]
    return df.loc[:, ["id", "_dlt_id"] + list(column_mapping.values()) + additional_columns]