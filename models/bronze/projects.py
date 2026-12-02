import duckdb
import pandas as pd

from models.utils.data_manipulation import (
    fetch_and_rename,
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
ADDITIONAL_PROPERTIES = ["nom__title"]


def projects(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    df_projects = fetch_raw_data(MAIN_TABLE, con)

    df_projects = df_projects.rename(columns=PROJETS_COLUMN)
    for property_name in ADDITIONAL_PROPERTIES:
        property_table = f"{MAIN_TABLE}__properties__{property_name}"
        df_property = fetch_raw_data(property_table, con)

        df_projects = fetch_property(
            df_projects,
            df_property,
            PROJETS_TITLE_COLUMNS,
        )

    return df_projects.loc[:, ["id"] + list(PROJETS_COLUMN.values()) + list(PROJETS_TITLE_COLUMNS.values())]
    
def populate_project_fields(
    df_tasks: pd.DataFrame, con: duckdb.DuckDBPyConnection
) -> pd.DataFrame:
    df_projects = fetch_projects(con)
    df_projets_relations = fetch_and_rename(
        "t_ches__properties__projet__relation",
        {
            "_dlt_parent_id": "task_dlt_id",
            "id": "notion_project_id",
        },
        con,
    )

    df_tasks_with_projects = df_tasks.merge(
        df_projets_relations, left_on="dlt_id", right_on="task_dlt_id", how="left"
    ).merge(
        df_projects,
        left_on="notion_project_id",
        right_on="notion_id",
        how="left",
    )

    # Remove join columns
    return df_tasks_with_projects.loc[
        :,
        ~df_tasks_with_projects.columns.isin(
            ["task_dlt_id", "notion_project_id", "notion_id"]
        ),
    ]




def fetch_projects(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    df_projects = fetch_and_rename("projets", PROJETS_COLUMN, con)
    df_project_titles = fetch_and_rename(
        "projets__properties__nom__title", PROJETS_TITLE_COLUMNS, con
    )
    df_projects = df_projects.merge(
        df_project_titles, left_on="dlt_id", right_on="dlt_parent_id", how="inner"
    )
    return df_projects.loc[
        :, ["notion_id", "project_title", "project_url", "project_status"]
    ]
