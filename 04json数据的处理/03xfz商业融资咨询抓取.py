import requests
import time
from jsonpath import jsonpath

for i in range(1, 11):
    print(i)
    url = 'https://www.xfz.cn/api/website/articles/?p={}&n=20&type=%E8%9E%8D%E8%B5%84%E6%B6%88%E6%81%AF'.format(i)

    response = requests.get(url=url)

    result = response.json()

    print(result)

    # 遍历所有的咨询信息提取
    for itme in result['data']:
        # print(itme)
        title = jsonpath(itme, '$.title')[0]
        authors = jsonpath(itme, '$..name')[0]
        photo = jsonpath(itme, '$.photo')[0]
        times = jsonpath(itme, '$.time')[0]
        print(title, authors, photo, times)
    time.sleep(3)
