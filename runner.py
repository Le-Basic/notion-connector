import duckdb
from hamilton import driver

from models import bronze, gold, silver

dr = driver.Builder().with_modules(bronze, silver, gold).build()

con = duckdb.connect("notion.duckdb")

results = dr.execute(inputs={"con": con}, final_vars=["test_bricks", "test_brick_days"])
print(results["cir_tickets_s3"])

def execute_pipeline(final_models: list[str]):
    con = _setup_connection()
    dr = _setup_driver()
    results = dr.execute(inputs={"con": con}, final_vars=final_models)
    for model in final_models:
        print(results[model])


def _setup_driver():
    return driver.Builder().with_modules(bronze, silver, gold).build()

def _setup_connection():
    return duckdb.connect("notion.duckdb")