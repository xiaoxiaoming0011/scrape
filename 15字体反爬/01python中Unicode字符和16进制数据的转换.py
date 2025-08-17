

s = '我在写网络爬虫的代码'

for i in s:
    #将字符转换为Unicode字符码
    u=ord(i)
    #将字符码转为16进制的数据
    print(i,hex(u))