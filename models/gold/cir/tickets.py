from datetime import date

import pandas as pd
from hamilton.function_modifiers import save_to

from utils import materialization  # noqa: F401  registers the `s3_csv` saver before @save_to.s3_csv is evaluated


@save_to.s3_csv(
    output_name_="cir_tickets_s3",
    bucket="notion-data",
    key=f"exports/cir_tickets/cir_tickets-{date.today().isoformat()}.csv",
)
def cir_tickets(int_tickets: pd.DataFrame) -> pd.DataFrame:
    return int_tickets
