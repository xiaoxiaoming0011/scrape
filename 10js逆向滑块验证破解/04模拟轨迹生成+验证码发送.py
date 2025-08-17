import random
import time
import json
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests
from jsonpath import jsonpath

session = requests.session()


def aes_encrypt(content):
    # 加密所需的密钥，需要以字节形式表示
    # key = "227v2xYeHTARsh1R".encode('utf-8')
    key = b"227v2xYeHTARsh1R"
    # 创建一个AES加密对象
    aes = AES.new(
        key=key,  # 密钥
        mode=AES.MODE_ECB)  # 加密模式为ECB
    # 将要加密的内容转换成字节形式，并进行填充
    raw = pad(content.encode('utf-8'), 16)
    # 使用AES对象对填充后的数据进行加密
    aes_res = aes.encrypt(raw)
    # 对加密后的结果进行Base64编码转换为字符串，以便进行传输或存储
    res = base64.b64encode(aes_res)
    # 打印加密后的结果
    # print(res.decode())
    return res.decode()


def get_track(st):
    '''模拟生成浏览器滑动的轨迹信息'''
    # 定义X轴和Y轴的起始位置
    x, y = 200, 300
    # 滑动总宽度
    width = random.randint(422, 428)
    # 保存滚动信息的列表
    track = ['{};200.00;300.00;0.00'.format(str(st)[-5:])]
    # 滑动距离的长度
    s = 0
    while s < width:
        st = st + random.randint(20, 35)
        # 随机生成一个滑动的距离
        w = random.randint(10, 50)
        s += w
        x += w
        # 时间
        t = str(st)[-5:]
        if s > width:
            s = width
        tr = '{};{:.2f};{:.2f};{:.2f}'.format(t, x, y, s)
        track.append(tr)


def get_uid():
    '''获取uid'''
    response = session.get('https://user.qunar.com/passport/login.jsp')
    cookie = response.cookies
    uid = cookie['QN1']
    return uid


# print(track)
def get_params():
    '''获取请求的参数'''
    openTime = int(time.time() * 1000)
    startTime = openTime + random.randint(1000, 3000)
    track = get_track(startTime)
    sinfo = {
        "openTime": openTime,
        "startTime": startTime,
        "endTime": int(time.time() * 1000),
        "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
        "uid": get_uid(),
        "track": track,
        "acc": [],
        "ori": [],
        "deviceMotion": [{"isTrusted": True} for i in range(10, 100)]
    }
    str_res = aes_encrypt(json.dumps(sinfo))
    params = {
        'appCode': "register_pc",
        'cs': "pc",
        'data': str_res,
        'orca': 2
    }
    return params


def main():
    # 1.发送请求模拟滑动验证
    url = 'https://vercode.qunar.com/inner/captcha/snapshot'
    parmas = get_params()
    response = session.post(url=url, json=parmas)
    # 获取滑动验证的中的数据token
    slideToken = jsonpath(response.json(), '$..cst')
    print('slideToken:', slideToken)
    # 2.请求发送获取手机验证码
    url2 = 'https://user.qunar.com/weblogin/sendLoginCode'
    params2 = {
        "usersource": "",
        "source": "",
        "ret": "",
        "ref": "",
        "business": "",
        "pid": "",
        "originChannel": "",
        "activityCode": "",
        "origin": "",
        "mobile": "13312797576",
        "prenum": "86",
        "loginSource": 1,
        "slideToken": slideToken,
        "smsType": 0,
        "appcode": "register_pc",
        "bella": "1683616182042##aa61064fe5832cf99c7129850219a38ebc406ad0",
        "captchaType": ""
    }
    response = session.post(url=url2, data=params2)
    print(response.json())
    # 3.登录
    vcode = input('请输入验证码：')
    mobile = '13312797576'
    url3 = 'https://user.qunar.com/weblogin/verifyMobileVcode'
    params3 = {
        "activityCode": "",
        "appcode": "register_pc",
        "business": "",
        "captchaType": "",
        "loginSource": 1,
        "mobile": mobile,
        "originChannel": "",
        "piccoloT": "login_register_pc",
        "pid": "",
        "prenum": "86",
        "ref": "",
        "ret": "",
        "slideToken": slideToken,
        "source": "",
        "type": "3",
        "usersource": "",
        "vcode": vcode
    }
    response = session.post(url=url3, json=params3)
    print(response.json())


if __name__ == '__main__':
    main()
# res = get_params()
# print(res)
'''
{
'ret': True,
 'errCode': 0,
  'errMsg': None,
   'data': {'code': 1, 'timestamp': 1718336404515,
   'cst': '9f620754948e547c66d697985c7937a8',
    'vcd': {
    'QN271AC': 'register_pc',
     'QN271RC': '9f620754948e547c66d697985c7937a8',
     'QN271SL': '9f620754948e547c66d697985c7937a8'}}}

{
    "data": {
        "needCaptcha": true
    },
    "errcode": 200,
    "errmsg": "success",
    "ret": true,
    "ver": 1
}


'1683616182042##aa61064fe5832cf99c7129850219a38ebc406ad0'
'1683616182042##aa61064fe5832cf99c7129850219a38ebc406ad0'

'''
