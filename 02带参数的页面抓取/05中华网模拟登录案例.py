'''
模拟登录，访问需要登录之后才能打开
    1.发送登录请求
    2.保存cookie信息
    3.携带cookie信息请求需要登陆的页面
'''
import requests

login_url = 'https://passport.china.com/logon'
headers = {
        'Referer':'https://passport.china.com/logon',
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
    }
params ={
    'userName':'17775990925',
    'password':'a546245426',

}
#发送请求进行登录
response = requests.post(url=login_url,headers=headers,data=params).text
print(response)

#请求需要登陆的的页面
reponse2 = requests.get('https://passport.china.com/logon',headers=headers).text
print(reponse2)