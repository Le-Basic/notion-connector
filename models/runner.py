import duckdb
from hamilton import driver

from models import bronze, gold, silver

dr = driver.Builder().with_modules(bronze, silver, gold).build()

con = duckdb.connect("notion.duckdb")
dr.visualize_execution(final_vars=["int_tickets"], inputs={"con": con})

results = dr.execute(inputs={"con": con}, final_vars=["test_bricks", "test_brick_days"])
print(results["cir_tickets_s3"])
