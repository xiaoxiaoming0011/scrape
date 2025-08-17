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
import requests

url = 'https://careers.tencent.com/tencentcareer/api/post/Query?timestamp=1717819452689&countryId=&cityId=&bgIds=&productId=&categoryId=40001001,40001002,40001003,40001004,40001005,40001006,40008,40002001,40002002,40003001,40003002,40003003,40004,40005001,40005002,40006,40007,40009,40010,40011&parentCategoryId=&attrId=1,2,3,5&keyword=&pageIndex=2&pageSize=10&language=zh-cn&area=cn'
response = requests.get(url=url)
# 获取返回的json数据:使用json方法获取响应的json数据会自动转换为字典
reult = response.json()
# 获取所有的岗位数据
Posts = reult['Data']['Posts']

# 遍历所有的岗位数据
for itme in Posts:
    print('岗位名称',itme['RecruitPostName'])
