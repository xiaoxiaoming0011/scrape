import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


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
    return  res.decode()
# 要加密的内容
content = '{"openTime": 1718029818730, "startTime": 1718029821714, "endTime": 1718029818730, "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36", "uid": "0000fa80254060ebb4c8fd1e", "track": null, "acc": [], "ori": [], "deviceMotion": [{"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}, {"isTrusted": true}]}'

if __name__ == '__main__':
    res = aes_encrypt(content)
    print(res)