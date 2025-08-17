import requests

url = 'https://liuyan.people.com.cn/v1/threads/list/df'

params = {
    "appCode": "PC42ce3bfa4980a9",
    "param": "{\"fid\":\"1325\",\"showUnAnswer\":1,\"typeId\":5,\"lastItem\":\"\",\"position\":\"0\",\"rows\":10,\"orderType\":2}",
    "signature": "b89f0c5e90e22b14dc89dc75b804a21b",
    "token": ""
}
headers = {
    "Cookie": "__jsluid_s=81dec4211337ce1337b1377c00173b3f; language=zh-CN; deviceId=e3c6502a-ca2a-46ab-8e8f-7c64fc941a25",
    "Referer": "https://liuyan.people.com.cn/threads/list?checkStatus=0&fid=1325&formName=%E8%B4%B5%E9%98%B3%E5%B8%82%E5%A7%94%E4%B9%A6%E8%AE%B0%E8%83%A1%E5%BF%A0%E9%9B%84&position=0&province=35&city=419&saveLocation=35&pForumNames=%E8%B4%B5%E5%B7%9E%E7%9C%81&pForumNames=%E8%B4%B5%E9%98%B3%E5%B8%82",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11"
}

response = requests.post(url, headers=headers)

print(response.text)
