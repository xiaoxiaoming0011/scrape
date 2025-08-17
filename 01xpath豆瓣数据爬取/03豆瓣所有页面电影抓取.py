import requests
from lxml import etree
import pandas as pd

def get_data(url,movie_info):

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
        movie_info['电影名'].append(li_name)
        # 详情
        text = li.xpath('.//p[1]/text()[2]')[0]
        li_text = text.strip()  # 去除两边的空格
        movie_info['时间/地区/类型'].append(li_text)
        # print(li_text)
        # 评论
        li_text1 = li.xpath('.//p/span/text()')
        movie_info['评论'].append(li_text1[0] if li_text1 else '')
        # 评分
        li_score = li.xpath('.//div/span[2]/text()')[0]
        movie_info['评分'].append(li_score)
        # 图片链接
        li_url = li.xpath('.//a/img/@src')[0]
        movie_info['图片链接'].append(li_url)

    # print(movie_info)


if __name__ == '__main__':
    movie_info = {
        '电影名': [],
        '时间/地区/类型': [],
        '评论': [],
        '评分': [],
        '图片链接': []
    }
    for pag in range(0,250,25):
        url = 'https://movie.douban.com/top250?start=%s&filter='% pag
        get_data(url,movie_info)
    data = pd.DataFrame(movie_info)

    data.to_excel('datas/电影data111.xlsx', index=False)
    print('成功')
