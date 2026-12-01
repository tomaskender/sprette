import os
from functools import lru_cache

from opensearchpy import OpenSearch


@lru_cache(maxsize=1)
def get_opensearch_client() -> OpenSearch:
    return OpenSearch(
        hosts=[os.getenv("OPENSEARCH_URL", "http://localhost:9200")],
        use_ssl=False,
        verify_certs=False,
        timeout=5,
    )


def close_opensearch_client() -> None:
    get_opensearch_client().close()
    get_opensearch_client.cache_clear()
