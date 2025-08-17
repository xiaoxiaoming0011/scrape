import requests
import re
from lxml import etree
from PIL import Image, ImageDraw, ImageFont
from ddddocr import DdddOcr
from fontTools.ttLib import TTFont
from concurrent.futures import ThreadPoolExecutor


class ParserFFontFile:
    '''解析字体文字中的映射关系'''
    # 实例化DdddOcr
    ocr = DdddOcr()

    def __init__(self, filename):
        fonts = TTFont(filename)
        # 获取字符和字形的映射关系
        maps = fonts.getBestCmap()
        self.font_maps = {chr(k): self.str_to_value(chr(k), filename) for k in maps}

    def str_to_value(self, unicode, font_file):
        '''识别字符在字体文件中的字形内容'''
        # 创建一张图片（彩色模式为RGB,大小为200*200像素，颜色为红色）
        img = Image.new('RGB', (200, 200), 'red')
        # 创建一个画笔
        draw = ImageDraw.Draw(img)
        # 加载字体文件
        font = ImageFont.truetype(font_file, 100)
        # 使用画笔在图片中写入内容
        draw.text((50, 50), unicode, font=font, fill='white')
        # 识别生成图片中的内容
        value = self.ocr.classification(img)
        return value


class SXSSpider:
    '''实习僧字体反爬实战案例数据抓取'''
    def __init__(self, start_page, end_page):
        self.urls = [
            f'https://www.shixiseng.com/interns?page={i}&type=intern&keyword=%E4%BA%A7%E5%93%81&area=&months=&days=&degree=&official=&enterprise=&salary=-0&publishTime=&sortType=&city=%E5%85%A8%E5%9B%BD&internExtend='
            for i in range(start_page, end_page)
        ]
        self.header = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
        }
        self.font_maps = {}
        self.data_list = []

    def get_font_maps(self, html):
        '''获取字体映射关系'''
        # 下载字体
        rand = re.search(r'src: url\(/interns/iconfonts/file\?rand=(.+?)\)', html).group(1)
        font_url = f'https://www.shixiseng.com/interns/iconfonts/file?rand={rand}'
        response = requests.get(url=font_url)
        with open('sxs.ttf', 'wb') as f:
            f.write(response.content)
        # 解析字体文件的映射关系
        self.font_maps = ParserFFontFile('sxs.ttf').font_maps
        # print('字体映射关系如下：', self.font_maps)

    def ger_html_page(self, url):
        '''获取页面数据'''
        response = requests.get(url=url, headers=self.header)
        html = response.text
        # 获取字体的映射关系
        self.get_font_maps(html)
        # 提取数据
        self.parser_page_data(html)

    def font_data_replace(self, var):
        '''字体数据替换'''
        for k, v in self.font_maps.items():
            var = var.replace(k, v)
        return var

    def parser_page_data(self, html):
        '''解析页面，提取数据'''
        html = etree.HTML(html)
        div_list = html.xpath('//div[@class="f-l intern-detail__job"]')
        print(len(div_list))
        # 遍历div获取所有的数据
        for div in div_list:
            job_name = self.font_data_replace(div.xpath('.//a/text()')[0])
            money = self.font_data_replace(div.xpath('./p[1]/span/text()')[0])
            city = self.font_data_replace(div.xpath('./p[@class="tip"]//span[1]/text()')[0])
            week = self.font_data_replace(div.xpath('.//span[@class="font" ][1]/text()')[0])
            month = self.font_data_replace(div.xpath('.//span[@class="font" ][2]/text()')[0])
            result = f'岗位：{job_name}, 薪资：{money}, 城市：{city}, 工作时间：{week}|{month}'
            print(result)
            self.data_list.append(result)

    def run(self):
        '''运行爬虫'''
        with ThreadPoolExecutor(max_workers=5) as executor:
            executor.map(self.ger_html_page, self.urls)
        print(f"总共抓取到 {len(self.data_list)} 条数据")

    def save_data(self, file_path):
        '''保存数据到文件'''
        with open(file_path, 'w', encoding='utf-8') as f:
            for item in self.data_list:
                f.write(item + '\n')


if __name__ == '__main__':
    sxs = SXSSpider(start_page=1, end_page=5)
    sxs.run()
    sxs.save_data('./data/data1.txt')
