from dateutil.utils import today
import datetime

import pandas as pd
from hamilton.function_modifiers import save_to


@save_to.sharepoint_csv(file_name="bricks.csv", output_name_="upload_bricks")
def workload_bricks(bricks: pd.DataFrame) -> pd.DataFrame:

    df_bricks = bricks.copy()

    df_bricks = _filter_valid_bricks(df_bricks)
    df_bricks = _compute_fields_validity(df_bricks)
    df_bricks = _compute_less_than_3_months_field(df_bricks)
    df_bricks = _compute_is_valid(df_bricks)
    df_bricks = _add_business_days_count(df_bricks)

    df_bricks = df_bricks.rename(
        columns={
            "id": "notion_task_id",
        },
        errors="raise",
    )

    return df_bricks.loc[
        :,
        [
            "notion_task_id",
            "notion_task_url",
            "notion_task_status",
            "notion_task_start_date",
            "notion_task_end_date",
            "notion_task_days_passed",
            "notion_task_days_allocated",
            "notion_task_parent_dlt_id",
            "notion_task_unique_id",
            "notion_task_created_time",
            "notion_task_last_edited_time",
            "notion_responsable_id",
            "responsable",
            "notion_task_title",
            "role_title",
            "project_status",
            "project_url",
            "project_title",
            "allocated_per_business_day",
            "business_days_count",
            "has_periode",
            "has_role",
            "has_allocation",
            "has_responsable",
            "is_future_or_current_periode",
            "is_in_less_than_3_months",
            "is_valid",
        ],
    ]


def _compute_is_valid(df_bricks: pd.DataFrame) -> pd.DataFrame:
    df_bricks["is_valid"] = df_bricks.apply(
        lambda row: (
            row["has_periode"]
            and row["has_role"]
            and row["has_allocation"]
            and row["has_responsable"]
            and row["is_future_or_current_periode"]
        ),
        axis=1,
    )
    return df_bricks


def _compute_fields_validity(df_bricks: pd.DataFrame) -> pd.DataFrame:
    df_bricks["has_periode"] = (df_bricks["notion_task_start_date"].notna()) & (
        df_bricks["notion_task_end_date"].notna()
    )
    df_bricks["has_role"] = df_bricks["role_title"].notna()

    df_bricks["has_allocation"] = df_bricks["notion_task_days_allocated"].notna()
    df_bricks["has_responsable"] = df_bricks["responsable"].notna()

    df_bricks["is_future_or_current_periode"] = df_bricks["notion_task_end_date"].gt(
        pd.Timestamp.today()
    )
    return df_bricks


def _add_business_days_count(df_tasks: pd.DataFrame) -> pd.DataFrame:
    df_tasks["business_days_count"] = df_tasks.apply(
        lambda row: (
            pd.bdate_range(
                start=row["notion_task_start_date"],
                end=row["notion_task_end_date"],
            ).size
            if pd.notnull(row["notion_task_start_date"])
            and pd.notnull(row["notion_task_end_date"])
            else None
        ),
        axis=1,
    )
    df_tasks["allocated_per_business_day"] = df_tasks.apply(
        lambda row: (
            (row["notion_task_days_allocated"] / row["business_days_count"])
            if (
                (row["notion_task_days_allocated"] is not None)
                and (row["business_days_count"] != 0)
            )
            else 0
        ),
        axis=1,
    )
    return df_tasks


def _compute_less_than_3_months_field(df_bricks: pd.DataFrame) -> pd.DataFrame:
    three_months_from_now_ts = pd.Timestamp(
        datetime.datetime.now().date()
    ) + pd.DateOffset(months=3)
    df_bricks["is_in_less_than_3_months"] = (
        three_months_from_now_ts > df_bricks["notion_task_start_date"]
    ) & (df_bricks["notion_task_start_date"].notna())
    return df_bricks


def _filter_valid_bricks(df_bricks: pd.DataFrame) -> pd.DataFrame:
    df_bricks_without_over = df_bricks[
        ~(df_bricks["notion_task_status"].isin(["Annulé", "Terminé"]))
    ]
    inactive_project_statuses = [
        "Prospection",
        "TdR en cours",
        "Début de négociation",
        "Dead",
        "Fini",
    ]
    df_bricks_without_inactive_projects = df_bricks_without_over[
        ~(df_bricks_without_over["project_status"].isin(inactive_project_statuses))
    ]
    return df_bricks_without_inactive_projects
