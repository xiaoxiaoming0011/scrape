import requests
import os
from jsonpath import jsonpath

url = 'https://www.myfreemp3.com.cn/'
header = {
    'User-Agent': 'MQQBrowser/26 Mozilla/5.0 (Linux; U; Android 2.3.7; zh-cn; MB200 Build/GRJ22; CyanogenMod-7) AppleWebKit/533.1 (KHTML, like Gecko) Version/4.0 Mobile Safari/533.1',
    'X-Requested-With': 'XMLHttpRequest'
}
params = {
    'input': '周杰伦',
    'filter': 'name',
    'page': 1,
    'type': 'netease'
}

# 发送POST请求
res = requests.post(url, data=params, headers=header)
response_json = res.json()  # 解析JSON响应
print(response_json)

datas = res.json()['data']['list']
#判断是否寻找周杰伦这个文件夹，没有则创建
if not os.path.isdir('周杰伦'):
    os.mkdir('周杰伦')
# 遍历歌曲信息
for i in datas:
    # title = jsonpath(i,'$.title')
    # 歌曲名称
    title = i.get('title')
    # 歌手信息
    author = i.get('author')
    # 歌词
    lrc = i.get('lrc')
    # 图片
    img_url = i.get('pic')
    # 歌曲的下载地址
    mp3_url = i.get('url')
    print(title, author, lrc, img_url, mp3_url)
