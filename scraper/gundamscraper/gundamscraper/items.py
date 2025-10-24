# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class GundamscraperItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass

class Card(scrapy.Item):
    id = scrapy.Field()
    name = scrapy.Field()
    block_icon= scrapy.Field()
    rarity = scrapy.Field()
    image = scrapy.Field()
    level = scrapy.Field()
    cost = scrapy.Field()
    color = scrapy.Field()
    card_type = scrapy.Field()
    ap = scrapy.Field()
    hp = scrapy.Field()
    text = scrapy.Field()
    zone = scrapy.Field()
    trait = scrapy.Field()
    card_link = scrapy.Field()
    source_title = scrapy.Field()
    set_name = scrapy.Field()

