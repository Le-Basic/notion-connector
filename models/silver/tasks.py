import pandas as pd

from models.utils.data_manipulation import fetch_relation


def tasks(
    raw_tasks: pd.DataFrame,
    raw_mapping_from_tasks_to_roles: pd.DataFrame,
    raw_roles: pd.DataFrame,
    raw_mapping_from_tasks_to_projects: pd.DataFrame,
    raw_projects: pd.DataFrame,
) -> pd.DataFrame:
    df_tasks = raw_tasks.copy()
    df_from_tasks_to_roles = raw_mapping_from_tasks_to_roles.copy()
    raw_roles = raw_roles.copy()

    df_from_tasks_to_project = raw_mapping_from_tasks_to_projects.copy()
    df_projects = raw_projects.copy()
    df_tasks["notion_task_start_date"] = pd.to_datetime(
        df_tasks["notion_task_start_date"], format="ISO8601", utc=True
    ).dt.tz_convert(None)
    df_tasks["notion_task_end_date"] = pd.to_datetime(
        df_tasks["notion_task_end_date"], format="ISO8601", utc=True
    ).dt.tz_convert(None)

    df_tasks_with_roles = fetch_relation(df_tasks, df_from_tasks_to_roles, raw_roles)
    df_tasks_with_projects = fetch_relation(
        df_tasks_with_roles, df_from_tasks_to_project, df_projects
    )

    return df_tasks_with_projects
