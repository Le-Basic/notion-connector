import duckdb
import pandas as pd

from models.utils.data_manipulation import AdditionalProperties, build_enriched_object

PROJECTS_COLUMNS = {
    "properties___tat__status__name": "project_status",
    "url": "project_url",
}
ADDITIONAL_PROPERTIES: list[AdditionalProperties] = [
    {"name": "_empty__title", "columns_mapping": {"text__content": "project_title"}},
]

MAIN_TABLE = "projets"


def raw_projects(notion_db_extract: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    return build_enriched_object(
        notion_db_extract, MAIN_TABLE, PROJECTS_COLUMNS, ADDITIONAL_PROPERTIES
    )
