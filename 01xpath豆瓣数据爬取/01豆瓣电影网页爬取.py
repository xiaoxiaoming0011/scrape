import requests
import json

url = 'https://movie.douban.com/top250?start=0&filter='
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
response = requests.get(url=url, headers=headers).text

print(response)

with open('datas/douban.html', 'w', encoding='utf-8') as f:
    f.write(response)

