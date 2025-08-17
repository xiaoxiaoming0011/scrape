import json

'''
json.loads():将json数据转换成python中的数据格式
json.dumps():将python数据转换成json中的数据格式
json.dump()
json.load()
'''
# with open('datas.json','r',encoding='utf-8') as f:
#     js_data = f.read()
#     # print(js_data)
#     #将json数据转换成python中的数据格式
#     py_data = json.loads(js_data)
#     print(py_data)
#     print(py_data['name'])
data2 = {'name': '张三',
         'age': 18,
         'skill': ['python', 'java', 'html', 'css', 'C++', 'js', 'myaql'],
         'isDelte': True,
         'isActive': False,
         'addr': None
         }
#将python的数据写入json文件方式一
# js_data2 = json.dumps(data2, ensure_ascii=False)  # 转换成中文ensure_ascii=False
# print(js_data2)
#
# with open('../movieinfo/data2.json', 'w', encoding='utf-8') as f:
#     f.write(js_data2)
# 方式二使用
# json.dump(data2,open('../movieinfo/data3.json','w',encoding='utf8'),ensure_ascii=False,indent=2)

#将文件中的json数据读取出来转换成python文件格式的方法二
rad = json.load(open('datas.json', 'r', encoding='utf8'))
print(rad)