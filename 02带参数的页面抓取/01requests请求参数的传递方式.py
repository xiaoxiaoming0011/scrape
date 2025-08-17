'''
方式一:
    直接拼接url在后面
'''
# requests请求传递参数查询
import requests
url = 'https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=%E9%95%BF%E5%9F%8E'
headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
response = requests.get(url=url,headers=headers)
print(response.content.decode())


# 方式二:
# 通过params传递参数
import requests
url = 'https://www.baidu.com/s'
headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
#请求参数（查询参数）
params = {
    'ie': 'utf-8',
    'wd': '长城'
}
#发送请求参数时，使用params进行传递
response = requests.get(url=url,headers=headers,params=params)
print(response.content.decode())
