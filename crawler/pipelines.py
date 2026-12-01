from sprette.opensearch import get_opensearch_client


class OpenSearchPipeline:
    collection_name = "wiki_sections"

    def open_spider(self):
        self.client = get_opensearch_client()

    def process_item(self, item):
        self.client.index(
            index="wikipedia_index",
            op_type="index",
            id=f"{item['url']}#{item['section_name']}",
            body=item
        )

        return item
