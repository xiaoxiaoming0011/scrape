'''
模拟登录，访问需要登录之后才能打开
    1.发送登录请求
    2.保存cookie信息
    3.携带cookie信息请求需要登陆的页面
'''
'''
方式一：以字典格式传递
    cookies = {} 
    requests.post(cookies = cookies)
方式二：以字符串格式cookie值
    headers={
    'cookies':'字符串格式cookie值'
    }
    request.get()
'''
import requests
# 以字符串格式cookie值
headers = {
    'Referer':'https://passport.china.com/logon',
    'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11',
    'Cookie':'SESSION_COOKIE=46; lastlogindate=2024-06-08; lastloginip=117.189.6.118; nickname=china_2823hxfg16791058; lastlogindate=2024-06-08; lastlogintime="11:19:29"; lastloginip=117.189.6.118; bindMobile="1@177*****925"; CHINACOMID=eee2fc04-74f0-4ad3-bd0a-1c4d3836880a0; CP_USER=FKBo6w-aaDELXK1EnoT3DPk1faoTCuWOzIpsuaQNIsJWqiRz6o9drrZQMJZRRbngi7eJikd0sv41eZDrzksZGmumfJyC7TEP5dMN41%2F1QIHag0K39t%2FVBxzGqQTN85yGuLAK2FjPnX%2FAOb5kZlCEuV7btKkTB7ouojqsGhtpgUJAKqvmO2nQW1sYHgExU64ykW1kKFepm4Jx7934LhitAteLZ5EQuicAmlLJ6WjemIAiC44IuLq2ow%3D%3D; CP_USERINFO=4Gkk4uas%2FGU6V4cAn8Kr14YtZHaRsQ3bb0iKxhYvuaLYLT-rPEFbvbaQzjvqSKm2v8Fd1lQ14weg0PM1aAxGqjzFStaNWwdXEhS3Zzs0jusNqPIZSkWIUHBpa7NyrsBUv2O8QVvh3O4yqW9wAjnfpw%3D%3D; china_variable=jpEe7N32pYz8SAjCjL8fnh2eLZiI1D/EC6dYmS6/lLUOPrHJGj-IxLIHbACvhNcaC9z3Z8pi2hy0JtYoQGGXmsutg32di8lhAZaSKKJ8BFBt-lJZl7B3R-LY1hWhKpza; lastlogintime="11:19:29"'
}


#
# 请求需要登陆的的页面
reponse2 = requests.get('https://passport.china.com',headers=headers)
print(reponse2.content.decode())


