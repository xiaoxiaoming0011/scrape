'''
案例一：
请求地址：https://www.chaojiying.com/user/login/
请求参数：
    user: nullclears
    pass: xm@752&2024
    imgtxt: m8mv
    act: 1

破解步骤：
    1.发送请求获取验证码图片
    2.识别验证码的内容
    3.发送求全部

验证码识别：
    oct:使用第三方库：ddddocr
        安装命令：pip intall ddddocr
'''
# 识别验证码的库
import ddddocr
import requests

'''获取cookie需要新建session'''
session = requests.session()
# 1.获取验证码
url1 = 'https://www.chaojiying.com/include/code/code.php?u=1'
response = session.get(url=url1)

# 2.识别验证码
ocr = ddddocr.DdddOcr()  # 创建对象

code = ocr.classification(response.content)  # 识别结果
print('识别结果：', code)
# 写入文件
with open('../movieinfo/code.jpg', 'wb', ) as f:
    f.write(response.content)
# 3.登录
url = 'https://www.chaojiying.com/user/login/'
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; U; Linux x86_64; zh-CN; rv:1.9.2.10) Gecko/20100922 Ubuntu/10.10 (maverick) Firefox/3.6.10'
}
params = {
    'user': 'nullclears',
    'pass': 'xm@752&2024',
    'imgtxt': code,
    'act': '1'
}
response = session.post(url=url, headers=headers, data=params)
print(response.text)
# 检查是否登录成功
if "欢迎" in response.text:
    print("登录成功")
else:
    print("登录失败")


