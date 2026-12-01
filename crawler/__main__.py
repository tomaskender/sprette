from scrapy.crawler import CrawlerProcess
from sprette.opensearch import close_opensearch_client, get_opensearch_client

from crawler.pipelines import OpenSearchPipeline
from crawler.spiders.WikipediaSectionSpider import WikipediaSectionSpider


def main() -> None:
    client = get_opensearch_client()

    try:
        index_name = "wikipedia_index"
        if not client.indices.exists(index=index_name):
            response = client.indices.create(
                index=index_name,
                body={"settings": {"index": {"number_of_shards": 1}}},
            )
            print("Index created:", response)
        else:
            print(f"Index '{index_name}' already exists.")

        process = CrawlerProcess(
            settings={
                "DEPTH_LIMIT": 2,
                "ROBOTSTXT_OBEY": True,
                "CONCURRENT_REQUESTS_PER_DOMAIN": 4,
                "DOWNLOAD_DELAY": 1,
                "USER_AGENT": "SpretteCrawler/0.1 (local development)",
                "ITEM_PIPELINES": {
                    OpenSearchPipeline: 300,
                },
            }
        )
        process.crawl(WikipediaSectionSpider)
        process.start()
    finally:
        close_opensearch_client()


if __name__ == "__main__":
    main()
