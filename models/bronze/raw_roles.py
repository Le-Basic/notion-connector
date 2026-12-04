import duckdb
import pandas as pd

from models.utils.data_manipulation import (
    fetch_property,
    fetch_raw_data,
)

ROLES_COLUMNS = {"id": "notion_id"}
ROLES_TITLE_COLUMNS = {"plain_text": "role_title"}

MAIN_TABLE = "r_les"
ADDITIONAL_PROPERTIES: list[str] = ["r_le__title"]


def raw_roles(notion_db_extract: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    df_roles = fetch_raw_data(MAIN_TABLE, notion_db_extract)

    for property_name in ADDITIONAL_PROPERTIES:
        property_table = f"{MAIN_TABLE}__properties__{property_name}"
        df_property = fetch_raw_data(property_table, notion_db_extract)
        df_roles = fetch_property(
            df_roles,
            df_property,
            ROLES_TITLE_COLUMNS,
        )

    return df_roles.loc[:, ["id", "role_title", "_dlt_id"]]
