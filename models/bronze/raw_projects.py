import duckdb
import pandas as pd

from models.utils.data_manipulation import (
    fetch_property,
    fetch_raw_data,
)

PROJETS_COLUMN = {
    "properties___tat__status__name": "project_status",
    "url": "project_url",
}

PROJETS_TITLE_COLUMNS = {
    "text__content": "project_title",
}

MAIN_TABLE = "projets"
ADDITIONAL_PROPERTIES = ["_empty__title"]


def raw_projects(notion_db_extract: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    df_projects = fetch_raw_data(MAIN_TABLE, notion_db_extract)

    df_projects = df_projects.rename(columns=PROJETS_COLUMN)
    for property_name in ADDITIONAL_PROPERTIES:
        property_table = f"{MAIN_TABLE}__properties__{property_name}"
        df_property = fetch_raw_data(property_table, notion_db_extract)

        df_projects = fetch_property(
            df_projects,
            df_property,
            PROJETS_TITLE_COLUMNS,
        )

    return df_projects.loc[
        :, ["id"] + list(PROJETS_COLUMN.values()) + list(PROJETS_TITLE_COLUMNS.values())
    ]
