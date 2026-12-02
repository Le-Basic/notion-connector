import duckdb
import pandas as pd

from models.utils.data_manipulation import fetch_raw_data


def mapping_from_tasks_to_roles(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    return fetch_raw_data("t_ches__properties__r_le_r_esponsable__relation", con).loc[:, ["id", "_dlt_parent_id"]]