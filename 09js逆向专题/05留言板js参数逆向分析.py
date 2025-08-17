import json

import hashlib

appCode = 'PC42ce3bfa4980a9'
params = {'fid': '1325',
          'showUnAnswer': 1,
          'typeId': 5,
          'lastItem': '19188425',
          'position': '0',
          'rows': 10,
          'orderType': 2
          }


def md5_handle_pwd(pwd):
    '''加密逆向还原'''
    str_pwd = pwd
    m5 = hashlib.md5()
    m5.update(str_pwd.encode('utf-8'))
    return m5.hexdigest()


n = md5_handle_pwd(appCode)[0:16]
print(n)
#
s = '/v1/threads/list/df' + json.dumps(params) + md5_handle_pwd(appCode)[0:16]

print(s.replace(' ',''))

sign = md5_handle_pwd(s.replace(' ',''))
print(sign)
'''
replace(' ','')把空格替换成空值
a2eb17f65d6f4b3fca5ef59c8b6fcded
a2eb17f65d6f4b3f
a2eb17f65d6f4b3f

2215cf89ca5ee90a5d8fe3efc2f6b3e6
2215cf89ca5ee90a5d8fe3efc2f6b3e6
19188425
19188425

/v1/threads/list/df{"fid":"1325","showUnAnswer":1,"typeId":5,"lastItem":"19188425","position":"0","rows":10,"orderType":2}a2eb17f65d6f4b3f'
/v1/threads/list/df{"fid":"1325","showUnAnswer":1,"typeId":5,"lastItem":"19732476","position":"0","rows":10,"orderType":2}a2eb17f65d6f4b3f

'''
