'''
https://careers.tencent.com/tencentcareer/api/post/Query
timestamp: 1717819452689
countryId:
cityId:
bgIds:
productId:
categoryId: 40001001,40001002,40001003,40001004,40001005,40001006,40008,40002001,40002002,40003001,40003002,40003003,40004,40005001,40005002,40006,40007,40009,40010,40011
parentCategoryId:
attrId: 1,2,3,5
keyword:
pageIndex: 2
pageSize: 10
language: zh-cn
area: cn
'''
'''
              "Id": 0,
                "PostId": "1702542799682936832",
                "RecruitPostId": 99895,
                "RecruitPostName": "《逆战：未来》3D特效设计师",
                "CountryName": "中国",
                "LocationName": "深圳",
                "BGName": "IEG",
                "ComCode": "",
                "ComName": "",
                "ProductName": "腾讯游戏",
                "CategoryName": "设计",
                "Responsibility": "1.负责特效设计任务，根据特效设计流程，参与游戏内特效效果制作；\r\n2.审核外包提交的特效资源，指导外包制作；\r\n3.积累和共享特效设计经验，编写课件并培养新人。",
                "LastUpdateTime": "2024年06月08日",
                "PostURL": "http://careers.tencent.com/jobdesc.html?postId=1702542799682936832",
                "SourceID": 1,
                "IsCollect": false,
                "IsValid": true,
                "RequireWorkYearsName": "三年以上工作经验"
'''
# 1717821334385
# 1717819452689
import requests
import pandas as pd
import time

# f = open('../movieinfo/岗位信息.txt', 'a', encoding='utf-8')
data = {
    '岗位名称': [],
    '国家名称': [],
    '位置名称': [],
    '产品名称': [],
    '类别名称': [],
    '责任': [],
    '上一个更新时间': [],
    '帖子URL': [],
    '经验条件': []
}
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
# data = []
# print(int(time.time()*1000))
for i in range(1, 101):

    params = {
        'pageIndex': i,
        'timestamp': int(time.time() * 1000),  # 1717819452689 17开头就是时间戳
        'categoryId': '40001001,40001002,40001003,40001004,40001005,40001006,40008,40002001,40002002,40003001,40003002,40003003,40004,40005001,40005002,40006,40007,40009,40010,40011',
        'attrId': '1,2,3,5',
        'pageSize': 20,
        'language': 'zh-cn',
        'area': 'cn',
        'countryId': '',
        'cityId': '',
        'bgIds': '',
        'productId': '',
        'keyword': ''
    }
    url = 'https://careers.tencent.com/tencentcareer/api/post/Query'
    response = requests.get(url, params=params,headers=headers)
    # 获取返回的json数据:使用json方法获取响应的json数据会自动转换为字典
    reult = response.json()
    # 获取所有的岗位数据
    Posts = reult['Data']['Posts']

    # 遍历所有的岗位数据
    for itme in Posts:
        RecruitPostName = itme['RecruitPostName']
        data['岗位名称'].append(RecruitPostName)
        CountryName = itme['CountryName']
        data['国家名称'].append(CountryName)
        LocationName = itme['LocationName']
        data['位置名称'].append(LocationName)
        ProductName = itme['ProductName']
        data['产品名称'].append(ProductName)
        CategoryName = itme['CategoryName']
        data['类别名称'].append(CategoryName)
        Responsibility = itme['Responsibility']
        data['责任'].append(Responsibility)
        LastUpdateTime = itme['LastUpdateTime']
        data['上一个更新时间'].append(LastUpdateTime)
        PostURL = itme['PostURL']
        data['帖子URL'].append(PostURL)
        RequireWorkYearsName = itme['RequireWorkYearsName']
        data['经验条件'].append(RequireWorkYearsName)
        print(RecruitPostName, CountryName, LocationName, ProductName, CategoryName, Responsibility, LastUpdateTime, PostURL, RequireWorkYearsName)
        # print(itme)
        # 将岗位写进去
        # f.write(str(itme))
# print(data)
# 关闭文件
# f.close()
# data = pd.DataFrame(data)
# data.to_excel('../movieinfo/Tx招聘信息.xlsx', index=False)
# print('成功')
# 将数据转换为DataFrame并保存为Excel文件
# print(data)
df = pd.DataFrame(data)
df.to_excel('datas/腾讯招聘信息100.xlsx', index=False)
print('爬取成功')