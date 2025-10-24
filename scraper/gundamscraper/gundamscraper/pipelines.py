# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class GundamscraperPipeline:
    def process_item(self, item, spider):

        adapter = ItemAdapter(item)
        
        # Convert url to full url
        base_url = "https://www.gundam-gcg.com/en/"
        url = adapter.get("image").removeprefix("../")
        new_url = base_url + url
        adapter["image"] = new_url

        # Remove white space and extra element
        text_list = adapter.get("text")
        if text_list:
            new_text = [text.strip() for text in text_list if text.strip()]
            adapter["text"] = new_text

        return item
