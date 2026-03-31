from typing import Callable, List, Union

import mcp.types as types
from airflow_client.client.api.dag_stats_api import DagStatsApi

from src.airflow.airflow_client import api_client

dag_stats_api = DagStatsApi(api_client)


def get_all_functions() -> list[tuple[Callable, str, str, bool]]:
    """Return list of (function, name, description, is_read_only) tuples for registration."""
    return [
        (get_dag_stats, "get_dag_stats", "Get DAG stats", True),
    ]


async def get_dag_stats(
    dag_ids: str,
) -> List[Union[types.TextContent, types.ImageContent, types.EmbeddedResource]]:
    """Get DAG statistics.

    Args:
        dag_ids: One or more DAG IDs separated by commas (e.g., "dag1,dag2,dag3").
                 Requires Airflow 2.10.0 or later.
    """
    response = dag_stats_api.get_dag_stats(dag_ids=dag_ids)
    return [types.TextContent(type="text", text=str(response.to_dict()))]
