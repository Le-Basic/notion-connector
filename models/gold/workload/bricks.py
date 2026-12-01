import pandas as pd
import datetime

def bricks(int_bricks: pd.DataFrame) -> pd.DataFrame:

    df_bricks = int_bricks.copy()

    df_bricks = _compute_fields_presence(df_bricks)
    df_bricks = _compute_less_than_3_months_field(df_bricks)
    df_bricks = _compute_readiness(df_bricks)

    return df_bricks

def compute_bricks_precomputed_fields(df_bricks: pd.DataFrame) -> pd.DataFrame:
    return df_bricks


def _compute_readiness(df_bricks: pd.DataFrame) -> pd.DataFrame:
    df_bricks["is_valid"] = df_bricks.apply(
        lambda row: (
            row["has_periode"]
            and row["has_role"]
            and row["has_allocation"]
            and row["has_responsable"]
        ),
        axis=1,
    )
    return df_bricks


def _compute_fields_presence(df_bricks: pd.DataFrame) -> pd.DataFrame:
    df_bricks["has_periode"] = (df_bricks["notion_task_start_date"].notna()) & (df_bricks["notion_task_end_date"].notna())
    df_bricks["has_role"] = df_bricks["role_title"].notna()

    df_bricks["has_allocation"] = df_bricks["notion_task_days_allocated"].notna()
    df_bricks["has_responsable"] = df_bricks["responsable"].notna()
    return df_bricks


def _compute_less_than_3_months_field(df_bricks: pd.DataFrame) -> pd.DataFrame:
    three_months_from_now_ts = pd.Timestamp(
        datetime.datetime.now().date()
    ) + pd.DateOffset(months=3)
    df_bricks["is_in_less_than_3_months"] = (three_months_from_now_ts > df_bricks["notion_task_start_date"]) & (df_bricks["notion_task_start_date"].notna())
    return df_bricks

