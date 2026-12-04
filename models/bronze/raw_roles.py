import duckdb
import pandas as pd

from models.utils.data_manipulation import AdditionalProperties, build_enriched_object

ADDITIONAL_PROPERTIES: list[AdditionalProperties] = [
    {"name": "r_le__title", "columns_mapping": {"plain_text": "role_title"}},
]

MAIN_TABLE = "r_les"


def raw_roles(notion_db_extract: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    return build_enriched_object(
        notion_db_extract, MAIN_TABLE, {}, ADDITIONAL_PROPERTIES
    )
