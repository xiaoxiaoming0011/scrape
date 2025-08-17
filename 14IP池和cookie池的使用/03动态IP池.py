import requests
import random


class DemoSpider:
    # 获取代理Ip的url
    ip_url = 'http://api.tianqiip.com/getip?secret=qyb2nhsd4oqpppq3&num=5&type=json&port=1&time=3&mr=1&sign=5fdfe76d5659ffd93a7210ed9b956cb5'
    def __init__(self):
        # 发送请求获取代理IP
        response = requests.get(self.ip_url)
        # 保存所有的代理IP
        self.ip_list = response.json()['data']

    def get_proxies_ip(self):
        # 随机获取一组IP
        return random.choice(self.ip_list)

    def get_html_page(self):
        """获取HTML页面"""
        url = 'https://www.baidu.com'
        header = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
        }
        ips = self.get_proxies_ip()
        proxies = {
            'http': 'https://{}:{}'.format(ips['ip'], ips['port'])
        }
        print(proxies)
        response = requests.get(url, proxies=proxies, headers=header)
        print(response.text)


if __name__ == '__main__':
    ge = DemoSpider()
    ge.get_html_page()
