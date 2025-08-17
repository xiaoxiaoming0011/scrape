'''
1.准备好所有url地址，放在一个列表中
2.遍历 url 进行请求
'''
import requests
from lxml import etree
import pandas as pd


class DouBan:

    def __init__(self):
        # 定义一个属性来保存所有的url地址
        self.url_list = []
        # 定义URL模板
        self.url_template = 'https://movie.douban.com/top250?start={}&filter='
        # 生成所有的URL保存在一个列表里面
        for i in range(10):
            url = self.url_template.format(i * 25)
            self.url_list.append(url)

            # 初始化一个字典来保存抓取的数据
            self.movie_info = {
                '电影名': [],
                '时间/地区/类型': [],
                '评论': [],
                '评分': [],
                '图片链接': []
            }
    def get_page_data(self,url):
        '''抓取单页数据的函数'''
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
        }
        respons = requests.get(url=url, headers=headers).text

        tree = etree.HTML(respons)
        # print(tree)
        list_li = tree.xpath('//ol[@class="grid_view"]/li')
        # print(list_li)
        for li in list_li:
            # 电影名
            li_name = li.xpath('.//a/img/@alt')[0]
            self.movie_info['电影名'].append(li_name)

            # 详情
            text = li.xpath('.//p[1]/text()[2]')[0]
            li_text = text.strip()  # 去除两边的空格
            self.movie_info['时间/地区/类型'].append(li_text)

            # 评论
            li_text1 = li.xpath('.//p/span[@class="inq"]/text()')
            li_comment = li_text1[0] if li_text1 else ''
            self.movie_info['评论'].append(li_comment)

            # 评分
            li_score = li.xpath('.//div/span[@class="rating_num"]/text()')[0]
            self.movie_info['评分'].append(li_score)

            # 图片链接
            li_url = li.xpath('.//a/img/@src')[0]
            self.movie_info['图片链接'].append(li_url)
            print('电影名: {}，时间/地区/类型: {}，评论: {}，评分: {}，图片链接: {}'.format(li_name, li_text, li_comment, li_score, li_url))
    def run(self):
        for url in self.url_list:
            print('-----------------开始抓取页面：',url)
            self.get_page_data(url)
        self.save_to_excel()
        print('数据已成功保存到电影data04.xlsx文件中')

    def save_to_excel(self):
        '''保存数据到Excel文件'''
        df = pd.DataFrame(self.movie_info)

        df.to_excel('datas/电影data04.xlsx', index=False)

if __name__ == '__main__':
    db = DouBan()
    db.run()