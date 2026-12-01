import pandas as pd


def int_bricks(int_tasks: pd.DataFrame) -> pd.DataFrame:
    df_tasks = int_tasks.copy()

    df_bricks = df_tasks[df_tasks["notion_task_level"] == "Brique"].drop(
        ["notion_task_level"], axis=1
    )

    return df_bricks