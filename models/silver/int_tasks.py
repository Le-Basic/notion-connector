import pandas as pd

from models.utils.data_manipulation import fetch_relation


def int_tasks(tasks: pd.DataFrame, mapping_from_tasks_to_roles: pd.DataFrame, roles: pd.DataFrame, mapping_from_tasks_to_projects: pd.DataFrame, projects: pd.DataFrame) -> pd.DataFrame:
    df_tasks = tasks.copy()
    df_from_tasks_to_roles = mapping_from_tasks_to_roles.copy()
    roles = roles.copy()

    df_from_tasks_to_project = mapping_from_tasks_to_projects.copy()
    df_projects = projects.copy()
    df_tasks["notion_task_start_date"] = pd.to_datetime(df_tasks["notion_task_start_date"], format="ISO8601", utc=True).dt.tz_convert(None)
    df_tasks["notion_task_end_date"] = pd.to_datetime(df_tasks["notion_task_end_date"])

    df_tasks_with_roles = fetch_relation(df_tasks, df_from_tasks_to_roles, roles)
    df_tasks_with_projects = fetch_relation(df_tasks_with_roles, df_from_tasks_to_project, df_projects)

    df_tasks_with_projects.to_csv("df_tasks_with_projects.csv")
    return df_tasks_with_projects



