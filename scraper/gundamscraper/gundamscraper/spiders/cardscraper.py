import scrapy
from gundamscraper.items import Card

class CardscraperSpider(scrapy.Spider):
    name = "cardscraper"
    allowed_domains = ["gundam-gcg.com"]
    start_urls = ["https://www.gundam-gcg.com/en/cards/?package="]

    def parse(self, response):
        for query in response.css('li.cardItem'):
            card = query.css('a').attrib['data-src']
            card_url = "https://www.gundam-gcg.com/en/cards/" + card
            yield response.follow(card_url, callback = self.parse_card)
        pass

    """ def parse_card(self,response):
        data = {}
        data["image"] = response.css("div.cardImage img").attrib['src']
        for row in response.css("div.cardDataRow"):
            key = row.css("dt.dataTit::text").get()
            value = row.css("dd.dataTxt::text").get()

            if key and value:
                data[key.strip()] = value.strip()

        yield data """

    def parse_card(self,response):
        card_item = Card()

        card_item["id"] = response.css("div.cardNo::text").get().strip()
        card_item["name"] = response.css("h1.cardName::text").get()
        card_item["block_icon"] = response.css("div.blockIcon::text").get()
        card_item["rarity"] = response.css("div.rarity::text").get().strip()
        card_item["image"] = response.css("div.cardImage img").attrib['src']
        data_rows = response.css("div.cardDataRow")
        params = response.css("dl.dataBox.side")
        card_item["level"] = params[0].css("dd.dataTxt::text").get()
        card_item["cost"] = params[1].css("dd.dataTxt::text").get()
        card_item["color"] = params[2].css("dd.dataTxt::text").get()
        card_item["card_type"] = params[3].css("dd.dataTxt::text").get()
        card_item["ap"] = params[4].css("dd.dataTxt::text").get()
        card_item["hp"] = params[5].css("dd.dataTxt::text").get()
        card_item["text"] = data_rows[1].css("div.dataTxt::text").getall()
        card_item["zone"] = data_rows[2].css("dd.dataTxt::text").get()
        card_item["trait"] = data_rows[3].css("dd.dataTxt::text").get()
        card_item["card_link"] = data_rows[4].css("dd.dataTxt::text").get()
        card_item["source_title"] = data_rows[6].css("dd.dataTxt::text").get()
        card_item["set_name"] = data_rows[7].css("dd.dataTxt::text").get()
        yield card_item
        
