from datetime import datetime

import pandas as pd
from dateutil import tz
from hamilton.function_modifiers import save_to


@save_to.sharepoint_csv(file_name="dump_infos.csv", output_name_="upload_dump_infos")
def workload_dump_infos() -> pd.DataFrame:
    paris_tz = tz.gettz("Europe/Paris")
    now = datetime.now(paris_tz)
    return pd.DataFrame([[1, str(now)]], columns=["id", "Update time"])
