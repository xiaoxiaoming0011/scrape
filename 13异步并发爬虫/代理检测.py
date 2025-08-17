import requests

proxies = {
    "https": "203.19.38.114:1080"
}
test_url = 'https://www.bing.com/'

try:
    test_res = requests.get(test_url, proxies=proxies, verify=False)
    print(test_res.json())
except requests.exceptions.RequestException as e:
    print(f"测试代理失败: {e}")
