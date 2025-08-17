'''

https://fanyi.baidu.com/sug
post
kw: python

'''

import requests

url = 'https://fanyi.baidu.com/sug'

#3post请求参数处理(同get请求一致)
word = input('enter a word:')
params = {
    'kw': word
}
headers = {
    'Referer':'https://fanyi.baidu.com/mtpe-individual/multimodal?query=p&lang=en2zh',
    'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36',
    '''Cookie''': '''BIDUPSID=841D76D586833542FC999F0F13C09796; PSTM=1716570165; BAIDUID=841D76D5868335427B4ADA2E7DEFAAEC:FG=1; newlogin=1; ZFY=8:A:AOAft2AbnsYbDiG8HLgv0Wf8imb7Fko19wuG2ps3o:C; BAIDUID_BFESS=841D76D5868335427B4ADA2E7DEFAAEC:FG=1; BAIDU_WISE_UID=wapp_1717495213207_54; H_WISE_SIDS=110085_603025_606787_282466_607589_607593_607894_607748_305470_607989_608325_608374_608442_608154_301668_606232; H_WISE_SIDS_BFESS=110085_603025_606787_282466_607589_607593_607894_607748_305470_607989_608325_608374_608442_608154_301668_606232; H_PS_PSSID=60299_60325; BA_HECTOR=2hakag24a4ah8l01042084211geijj1j6decv1v; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; PSINO=7; delPer=0; ab_sr=1.0.1_MDY3N2RmNTg1MGNiMDA3ZGY3NjdiZTdiNzIwNWU1NDkzZmNiYWQ4ZTkwZjA2MWIxYWEzNTYzMjdlYTE5NTU5NTNkMDBiNGEyOGFhMGYyMjcwYzJkNWVhMDJlMDY4MjUzZjFhMzIyYzZiYWFlNzA3ODFiYjc0Y2ZiODYzNjFkNTRkOWIzNWZjYmQ5NDQ5NTdlYzY2YThlMzVmZDkzMjBiZA==; RT="z=1&dm=baidu.com&si=13a1f3c3-f615-447b-a03a-b8cc140974ff&ss=lx8pv9re&sl=3&tt=477&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=4hb1"'''
}

response = requests.post(url=url,headers=headers,data=params)
dic_obj =response.json()
print(dic_obj['data'])
print(dic_obj['data'][0])
