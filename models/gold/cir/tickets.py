from datetime import date

import pandas as pd
from hamilton.function_modifiers import save_to


@save_to.s3_csv(
    output_name_="cir_tickets_s3",
    bucket="notion-data",
    key=f"exports/cir_tickets/cir_tickets-{date.today().isoformat()}.csv",
)
def cir_tickets(int_tickets: pd.DataFrame) -> pd.DataFrame:
    return int_tickets
