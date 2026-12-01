from scrapy import Spider


class WikipediaSectionSpider(Spider):
    name = "wikisection"
    allowed_domains = ["wikipedia.org"]
    start_urls = ["https://en.wikipedia.org/wiki/Norse_mythology"]

    def parse(self, response):
        for section in response.css("section[data-mw-section-id]"):
            yield {
                "url": response.url,
                "page_title": response.css("span.mw-page-title-main::text").get(),
                "section_name": section.css("::attr(data-mw-section-id)").get(),
                "text": " ".join(t.strip() for t in section.css(" ::text").getall()),
            }

        for href in response.css("a[rel='mw:WikiLink']::attr(href)").getall():
            yield response.follow(href, callback=self.parse)
