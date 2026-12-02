import dataclasses
from collections.abc import Collection
from typing import Any

import pandas as pd
from hamilton import registry
from hamilton.io import utils
from hamilton.io.data_adapters import DataSaver

from utils.s3 import get_s3_client
from utils.upload import upload_as_csv


@dataclasses.dataclass
class PandasS3CSVWriter(DataSaver):
    """Writes a DataFrame as a CSV object in S3 (Wasabi).

    Every dataclass field becomes a keyword argument of `to.s3_csv(...)`.
    """

    bucket: str
    key: str
    index: bool = False
    sep: str = ","
    exclude_columns: tuple[str, ...] = ("_dlt_id",)

    @classmethod
    def applicable_types(cls) -> Collection[type]:
        return [pd.DataFrame]

    def save_data(self, data: pd.DataFrame) -> dict[str, Any]:
        df = data.drop(columns=[c for c in self.exclude_columns if c in data.columns])
        body = df.to_csv(index=self.index, sep=self.sep).encode("utf-8")
        get_s3_client().put_object(
            Bucket=self.bucket,
            Key=self.key,
            Body=body,
            ContentType="text/csv",
        )
        return {
            **utils.get_dataframe_metadata(df),
            "s3": {"bucket": self.bucket, "key": self.key, "size": len(body)},
        }

    @classmethod
    def name(cls) -> str:
        return "s3_csv"

@dataclasses.dataclass
class SharepointCSVUploader(DataSaver):
    file_name: str
    @classmethod
    def applicable_types(cls) -> Collection[type]:
        return [pd.DataFrame]

    def save_data(self, data: pd.DataFrame) -> dict[str, Any]:
        upload_as_csv(data, self.file_name)
        return {
            **utils.get_dataframe_metadata(data),
            "sharepoint": {"file_name": self.file_name},
        }

    @classmethod
    def name(cls) -> str:
        return "sharepoint_csv"

registry.register_adapter(PandasS3CSVWriter)
registry.register_adapter(SharepointCSVUploader)
