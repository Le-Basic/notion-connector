import duckdb
import pandas as pd

from models.utils.data_manipulation import fetch_raw_data


def raw_mapping_from_tasks_to_roles(
    notion_db_extract: duckdb.DuckDBPyConnection,
) -> pd.DataFrame:
    return fetch_raw_data(
        "t_ches__properties__r_le_r_esponsable__relation", notion_db_extract
    ).loc[:, ["id", "_dlt_parent_id"]]
