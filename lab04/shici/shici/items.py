import scrapy


class ShiciItem(scrapy.Item):
    # 四个字段沿用教材声明；content 留给第三阶段，url 本实验不要求填入。
    name = scrapy.Field()
    author = scrapy.Field()
    content = scrapy.Field()
    url = scrapy.Field()
