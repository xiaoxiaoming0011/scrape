import random

import requests


class IPCookieMange:
    Users = [
        {"userName": "amidn1", "password": "123456"},
        {"userName": "amidn2", "password": "123456"},
        {"userName": "amidn3", "password": "123456"},
        {"userName": "amidn4", "password": "123456"},
        {"userName": "amidn5", "password": "123456"}
    ]
    login_url = 'https://passport.china.com/logon'
    # 代理IP获取的接口
    ip_url = 'http://api.tianqiip.com/getip?secret=qyb2nhsd4oqpppq3&num=5&type=json&port=1&time=3&mr=1&sign=5fdfe76d5659ffd93a7210ed9b956cb5'

    def __init__(self):
        # 创建一个IP池
        # 发送请求获取代理IP
        response = requests.get(self.ip_url)
        # 保存所有的代理IP
        self.ip_list = response.json()['data']
        # 创建一个cookie池和IP管理池
        self.cookie_proxies_list = []
        for user in self.Users:
            self.login_get_cookie(user)

    def login_get_cookie(self, user):
        """登录提取获取cookie的保存方法"""
        # 获取一个代理IP
        ips = self.ip_list.pop()
        proxies = {
            'http': 'https://{}:{}'.format(ips['ip'], ips['port'])
        }
        print(proxies)
        # 发送请求
        response = requests.post(url=self.login_url, data=user, proxies=proxies)
        # print(response.cookies)
        if response.status_code == 200:
            # 获取 cookie加入cookie中
            ip_cookie = [
                proxies, response.cookies
            ]
            self.cookie_proxies_list.append(ip_cookie)

    def get_cookie_ip(self):
        '''获取cookie方法'''
        return random.choice(self.cookie_proxies_list)


class SpiderDemo:
    '''初始化一个cookie管理对象'''
    ck = IPCookieMange()
    '''数据抓取的爬虫'''

    def get_html_page(self):
        '''发送请求获取HTML页面的'''
        url = 'https://passport.china.com/'
        # 每次发送请求前，都随机获取一个cookie来发送请求
        proxies, cookie = self.ck.get_cookie_ip()
        response = requests.get(url=url, cookies=cookie, proxies=proxies)
        # 提取页面数据
        self.parser_html(response.content.decode())

    def parser_html(self, html):
        '''解析页面提取数据的方法'''

    def save_data(self):
        '''保存数据的方法'''


if __name__ == '__main__':
    pass
