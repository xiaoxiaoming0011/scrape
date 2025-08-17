import requests



url = 'https://www.baidu.com'
header = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
    }
#准备代理IP  {'ip': '182.34.101.126', 'port': 40017}   "ip":"117.43.102.247","port":40001
ip = '117.43.102.247'
port = 40001
proxies ={
    'http':f'https://{ip}:{port}'
}
print(proxies)
response = requests.get(url,headers=header,proxies=proxies)
print(response.text)
