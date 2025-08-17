'''
//www.douyin.com/aweme/v1/play/?aid=6383&app_name=aweme&channel=channel_pc_web&device_platform=web&did=0&file_id=96690af922aa4946881fb5906d45b35d&fp=verify_lwq8g7tz_DtzXMVCZ_2ldy_4aLL_8Nny_JWfhSidw8YFe&is_play_url=1&line=0&referer=https%3A%2F%2Fwww.douyin.com%2F&sign=4d22ddb1847364c912eb2f090cd9c2cd&source=PackSourceEnum_FEED&target=7362886335486512425&user_agent=Mozilla%2F5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F125.0.0.0%20Safari%2F537.36&video_id=v0300fg10000con3fhrc77u3o5h7k5tg&webid=7373989752984405530&downgrade_264=1
'''
import requests

url = 'https://v3-web.douyinvod.com/cf9c8a1c758e86dd391505c20a5a3c0c/666494ff/video/tos/cn/tos-cn-ve-15c001-alinc2/o0D6F7yeFIwJAPWAhzxgFvzDfjtTAB7H0EZuOm/?a=6383&ch=0&cr=0&dr=0&er=0&cd=0%7C0%7C0%7C0&cv=1&br=4192&bt=4192&cs=0&ds=4&ft=LjhJEL998xl6u.PmD0P58lZW_3iXvC8wxVJE5siAlbPD-Ipz&mime_type=video_mp4&qs=0&rc=ZzY4ZzM4aTs5PGQ1PGQ8OUBpajg6ODY6Zms2cjMzNGkzM0AyXzEzNl8uNTExXi9jLTM2YSNxaGVscjRvY2tgLS1kLTBzcw%3D%3D&btag=c0000e00030000&cquery=100b&dy_q=1717863786&feature_id=46a7bb47b4fd1280f3d3825bf2b29388&l=20240609002306119C65D597592677C058'

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11"
}
reponse = requests.get(url,headers=headers)

with open('mp4/抖音视频.MP4', 'wb')as f:
    f.write(reponse.content)
