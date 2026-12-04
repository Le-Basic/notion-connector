import pandas as pd

from models.utils.data_manipulation import fetch_relation


def int_tickets(
    int_tasks: pd.DataFrame,
    mapping_from_tasks_to_parent_tasks: pd.DataFrame,
    int_bricks: pd.DataFrame,
) -> pd.DataFrame:
    df_tasks = int_tasks.copy()
    df_tickets = df_tasks[df_tasks["notion_task_level"] == "Ticket"].drop(
        ["notion_task_level"], axis=1
    )

    df_bricks = int_bricks.copy()
    df_bricks = df_bricks.rename(
        columns={"notion_task_title": "notion_brick_title"}, errors="raise"
    ).loc[:, ["id", "notion_brick_title"]]

    df_mapping = mapping_from_tasks_to_parent_tasks.copy()
    df_tickets = fetch_relation(df_tickets, df_mapping, df_bricks)
    return df_tickets
