'''
安装jsonpath : pip install jsonpath
'''
import json
from jsonpath import jsonpath

datas = json.load(open('datas.json', 'r', encoding='utf8'))
print(datas)

#使用json提取数据

title = jsonpath(datas,'$.title')[0]
name = jsonpath(datas,'$..name')[0]
photo = jsonpath(datas,'$.author.photo')[0]
tome = jsonpath(datas,'$.time')[0]
print(title,name,photo,tome)



