import os
from datetime import datetime

import boto3
from dotenv import load_dotenv

load_dotenv()

WASABI_ACCESS_KEY_ID = os.getenv("WASABI_ACCESS_KEY_ID", "")
WASABI_SECRET_ACCESS_KEY = os.getenv("WASABI_SECRET_ACCESS_KEY", "")
WASABI_ENDPOINT_URL = "https://s3.eu-west-2.wasabisys.com"
WASABI_REGION = "eu-west-2"


def get_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=WASABI_ENDPOINT_URL,
        aws_access_key_id=WASABI_ACCESS_KEY_ID,
        aws_secret_access_key=WASABI_SECRET_ACCESS_KEY,
        region_name=WASABI_REGION,
    )


def backup_duckdb(db_path: str = "notion.duckdb", bucket: str = "notion-data") -> None:
    today_timestamp = int(datetime.timestamp(datetime.now().replace(microsecond=0)))
    with open(db_path, "rb") as db:
        get_s3_client().put_object(
            Bucket=bucket,
            Key=f"notion-backups/notion-{today_timestamp}.duckdb",
            Body=db,
        )


if __name__ == "__main__":
    backup_duckdb()
