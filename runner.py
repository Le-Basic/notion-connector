from typing import Any

from hamilton import driver

import notion
from models import bronze, gold, silver


def execute_pipeline(final_models: list[str], overrides: dict[str, Any] | None = None):
    dr = _setup_driver()

    if overrides is None:
        results = dr.execute(final_vars=final_models)
    else:
        results = dr.execute(final_vars=final_models, overrides=overrides)

    for model in final_models:
        print(results[model])


def _setup_driver():
    return driver.Builder().with_modules(bronze, silver, gold, notion).build()


if __name__ == "__main__":
    execute_pipeline(
        final_models=["upload_bricks", "upload_bricks_days", "upload_dump_infos"]
    )
