'''
post请求的方法
参数传递：
    1.表单参数：from data
    data
    requests.post(url,data=字典参数)
    2.json参数
    json
    requests.post(url,json=字典参数)
'''
import requests

#百度翻译

url = 'https://fanyi.baidu.com/sug'
headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
    }
params = {
    'kw': 'python'
}
response = requests.post(url=url,headers=headers,data=params).text
print(response)
# print(response.content.decode())