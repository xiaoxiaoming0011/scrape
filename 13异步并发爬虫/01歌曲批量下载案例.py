import requests

url = 'https://www.myfreemp3.com.cn/'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest'
}
params = {
    'input': '周杰伦',
    'filter': 'name',
    'page': 1,
    'type': 'netease'
}


res = requests.post(url,headers=headers,data=params)
print(res.json())

