'''
js加密过程
export function hashPwd(pwd) {
    pwd = md5(pwd + 'Hq44cyp4mT9Fh5eNrZ67bjifidFhW%fb0ICjx#6gE59@P@Hr8%!WuYBa1yvytq$qh1FEM18qA8Hp9m3VLux9luIYpeYzA2l2W3Z');
    return pwd;
'''
import requests
from hashlib import md5


def md5_handle_pwd(pwd):
    '''加密逆向还原'''
    str_pwd = pwd + 'Hq44cyp4mT9Fh5eNrZ67bjifidFhW%fb0ICjx#6gE59@P@Hr8%!WuYBa1yvytq$qh1FEM18qA8Hp9m3VLux9luIYpeYzA2l2W3Z'
    m5 = md5()
    m5.update(str_pwd.encode('utf-8'))
    return m5.hexdigest()


params = {
    "email": "xiaoxiaoming752@163.com",
    "password": "yxm123456@"
}

res = md5_handle_pwd('yxm123456@')
print(res)


'''
dfd6245290c2ab6aa3f946e34666629e
dfd6245290c2ab6aa3f946e34666629e
'''

'''
def hashPwd(password):
"""密码加密的函数"""
data_string =password +
"Hg44cyp4mT9Fh5eNrz67bjifidFhw%fboIcjx#6gE59@P@Hr8%!wuYBa1yvytq$Gh1FEM18GA8Hp9m3VLUX91UIYpeYzA212W3Z"
    obj= hashlib.md5()
    obj.update(data_string.encode('utf-8'))
    md5_string =obj.hexdigest(
    return md5_string
res =requests.post(
ur1="https://www.94mxd.com.cn/mxd/user/signin"
json={
    "email":"xxxxxx@gq.com"
    'password":hashPwd('1234qwer')
    }
print(res.text)
print(res.cookies.get_dict())
'''
