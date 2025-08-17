# import requests
# from bs4 import BeautifulSoup
# import pandas as pd
#
# # 构造出DataFrame类型的数据
# # 构造一个字典
#
# # info= {
# #     '姓名':['校','不','器'],
# #     '性别':['男','女','男']
# # }
# # data = pd.DataFrame(mo)
# # print(data)
# # # 写进excel表格
# # data.to_excel('./info.xlsx', index=False)
#
# # url = 'https:www.baidu.com'
# # header = {
# #     'Referer': 'https://ssr1.scrape.center/',
# #     'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36'}
# # response = requests.get('https://p0.meituan.net/movie/283292171619cdfd5b240c8fd093f1eb255670.jpg@464w_644h_1e_1c',
# #                         headers=header)
#
# # with open('./tu/text.jpg','wb') as f:
# #     f.write(response.content)
# movie_info = {
#     '电影名字': [],
#     '类型': [],
#     '国家': [],
#     '时长': [],
#     '上映时间': [],
#     '分数': []
#
# }
# header = {
#     'Referer': 'https://ssr1.scrape.center/',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36'}
# for page in range(1, 11):
#     response = requests.get('https://ssr1.scrape.center/page/%d' % page, headers=header)
#
#     # print(response.text)
#     soup = BeautifulSoup(response.text, 'html.parser')
#     result = soup.find_all(name='div',
#                            class_='p-h el-col el-col-24 el-col-xs-9 el-col-sm-13 el-col-md-16')  # class是特数字符，要加_
#     # print(len(result))
#     for i in range(len(result)):
#         movie_info['电影名字'].append(result[i].h2.string)
#         # print(result[i].h2.string)
#         btn_list = result[i].find_all(name='button', class_="el-button category el-button--primary el-button--mini")
#         movie_type = ''
#         for btn in btn_list:
#             movie_type += (btn.span.string) + ','
#             movie_info['类型'].append(movie_type)
#         info_div = result[i].find_all(name='div', class_="m-v-sm info")
#         span_list_list = info_div[0].find_all(name='span')
#         movie_info['国家'].append(span_list_list[0].string)
#         movie_info['时长'].append(span_list_list[2].string)
#         span_list_list = info_div[1].find_all(name='span')
#         if len(span_list_list) > 0 :
#             movie_info['上映时间'].append(info_div[0].string)
#         else:
#             movie_info['上映时间'].append('')
#
#         pf = soup.find_all(name='p', class_="score m-t-md m-b-n-sm")
#         movie_info['分数'].append(pf[i].string.strip())
#         # print(pf[i].string.strip())
#         # strip()把字符串两边的空格删除
#         # print('-'*10)
#
# #
# data = pd.DataFrame(movie_info)
#
# # 写进excel表格
# data.to_excel('./movieinfo/info.xlsx', index=False)

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

movie_info = {
    '电影名字': [],
    '类型': [],
    '国家': [],
    '时长': [],
    '上映时间': [],
    '分数': []
}

header = {
    'Referer': 'https://ssr1.scrape.center/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36'
}

for page in range(1, 11):
    response = requests.get(f'https://ssr1.scrape.center/page/{page}', headers=header)
    soup = BeautifulSoup(response.text, 'html.parser')
    result = soup.find_all(name='div', class_='p-h el-col el-col-24 el-col-xs-9 el-col-sm-13 el-col-md-16')

    for i in range(len(result)):
        # 电影名字
        movie_info['电影名字'].append(result[i].h2.string)

        # 类型
        btn_list = result[i].find_all(name='button', class_="el-button category el-button--primary el-button--mini")
        movie_type = ','.join([btn.span.string for btn in btn_list])
        movie_info['类型'].append(movie_type)

        # 国家和时长
        info_div = result[i].find_all(name='div', class_="m-v-sm info")
        span_list_list = info_div[0].find_all(name='span')
        movie_info['国家'].append(span_list_list[0].string if len(span_list_list) > 0 else '')
        movie_info['时长'].append(span_list_list[2].string if len(span_list_list) > 2 else '')

        # 上映时间
        span_list_list = info_div[1].find_all(name='span')
        release_date = span_list_list[0].string if len(span_list_list) > 0 else ''
        movie_info['上映时间'].append(release_date)

        # 分数
        pf = result[i].find(name='p', class_="score m-t-md m-b-n-sm")
        movie_info['分数'].append(pf.string.strip() if pf else '')

# Convert to DataFrame
data = pd.DataFrame(movie_info)

# Ensure the directory exists
os.makedirs('./movieinfo', exist_ok=True)

# Write to Excel file
data.to_excel('../movieinfo/info.xlsx', index=False)

print("Data scraping and saving to Excel completed successfully.")
