"""A source that extracts data from Notion API"""

import os
from collections.abc import Iterator

import dlt
import duckdb
from dlt.common.typing import TDataItems
from dlt.sources import DltResource
from dotenv import load_dotenv

from .helpers.client import NotionClient
from .helpers.database import NotionDatabase

load_dotenv()
env_api_key = os.getenv("NOTION_API_KEY", "")

def notion_db_extract() -> duckdb.DuckDBPyConnection:
    """Loads all databases from a Notion workspace which have been shared with
    an integration.
    """
    pipeline = dlt.pipeline(
        pipeline_name="notion",
        destination="duckdb",
        dataset_name="notion_data",
    )
    selected_database_ids = [
        {"id": "66861714ea264e4cb4c65e1b0f278dde"},
        {"id": "17d6afc9ad648062a313c378efefbf70"},
        {"id": "c7682d38bf184583b6d7306ccbb31b99"},
    ]

    data = notion_databases(database_ids=selected_database_ids)

    info = pipeline.run(data)
    print(info)
    
    con = duckdb.connect("notion.duckdb")
    return con



@dlt.resource
def notion_pages(
    page_ids: list[str] | None = None, api_key: str = env_api_key
) -> Iterator[TDataItems]:
    """
    Retrieves pages from Notion.

    Args:
        page_ids (Optional[List[str]]): A list of page ids.
            Defaults to None. If None, the function will generate all pages
            in the workspace that are accessible to the integration.
        api_key (str): The Notion API secret key.

    Yields:
        Iterator[TDataItems]: Pages from Notion.
    """
    client = NotionClient(api_key)
    pages = client.search(filter_criteria={"value": "page", "property": "object"})

    for page in pages:
        blocks = client.fetch_resource("blocks", page["id"], "children")["results"]
        if page_ids and page["id"] not in page_ids:
            continue

        if blocks:
            yield blocks


@dlt.source
def notion_databases(
    database_ids: list[dict[str, str]] | None = None, api_key: str = env_api_key
) -> Iterator[DltResource]:
    """
    Retrieves data from Notion databases.

    Args:
        database_ids (List[Dict[str, str]], optional): A list of dictionaries
            each containing a database id and a name.
            Defaults to None. If None, the function will generate all databases
            in the workspace that are accessible to the integration.
        api_key (str): The Notion API secret key.

    Yields:
        DltResource: Data resources from Notion databases.
    """

    notion_client = NotionClient(api_key)

    if database_ids is None:
        search_results = notion_client.search(
            filter_criteria={"value": "database", "property": "object"}
        )
        database_ids = [
            {"id": result["id"], "use_name": result["title"][0]["plain_text"]}
            for result in search_results
        ]

    for database in database_ids:
        if "use_name" not in database:
            # Fetch the database details from Notion
            details = notion_client.get_database(database["id"])

            # Extract the name/title from the details
            database["use_name"] = details["title"][0]["plain_text"]

        notion_database = NotionDatabase(database["id"], notion_client)
        yield dlt.resource(  # type: ignore
            notion_database.query(),
            primary_key="id",
            name=database["use_name"],
            write_disposition="replace",
        )
