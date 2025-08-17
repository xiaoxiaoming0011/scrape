import requests


def get_proxies_ip():
    url = 'http://api.tianqiip.com/getip?secret=qyb2nhsd4oqpppq3&num=1&type=json&port=1&time=5&mr=1&sign=5fdfe76d5659ffd93a7210ed9b956cb5'

    response = requests.get(url)
    # pres = response.json()
    return response.json()


res = get_proxies_ip()
print(res)
