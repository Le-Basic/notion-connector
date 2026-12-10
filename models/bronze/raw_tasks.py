import duckdb
import pandas as pd

from models.utils.data_manipulation import AdditionalProperties, build_enriched_object

TASKS_COLUMNS = {
    "url": "notion_task_url",
    "properties__niveau_de_t_che__formula__string": "notion_task_level",
    "properties___tat__status__name": "notion_task_status",
    "properties__p_riode__date__start": "notion_task_start_date",
    "properties__p_riode__date__end": "notion_task_end_date",
    "properties__jours_pass_s__number": "notion_task_days_passed",
    "properties__jours_allou_s__number": "notion_task_days_allocated",
    "properties__t_che_parent__id": "notion_task_parent_dlt_id",
    "properties__id__unique_id__number": "notion_task_unique_id",
    "created_time": "notion_task_created_time",
    "last_edited_time": "notion_task_last_edited_time",
}
ADDITIONAL_PROPERTIES: list[AdditionalProperties] = [
    {"name": "nom__title", "columns_mapping": {"text__content": "notion_task_title"}},
    {
        "name": "_r_esponsable__people",
        "columns_mapping": {
            "name": "responsable",
            "id": "notion_responsable_id",
        },
    },
]

MAIN_TABLE = "t_ches"


def raw_tasks(notion_db_extract: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    df = build_enriched_object(
        notion_db_extract, MAIN_TABLE, TASKS_COLUMNS, ADDITIONAL_PROPERTIES
    )
    df_task_names = df.loc[:, ["id", "notion_task_title"]].copy()
    df_task_names["notion_task_title"] = (
        df_task_names["notion_task_title"].fillna("").astype(str)
    )
    df_task_names = df_task_names.groupby(by=["id"], as_index=False).agg(
        {"notion_task_title": " ".join}
    )

    df_task_other_properties = df.loc[:, ~df.columns.isin(["notion_task_title"])]
    df_task_other_properties = df_task_other_properties.drop_duplicates()

    df = df_task_other_properties.merge(
        df_task_names, on="id", how="left", validate="1:1"
    )
    return df
