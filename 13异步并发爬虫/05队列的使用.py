from queue import Queue

#创建一个队列对象
q = Queue()

#添加数据
q.put(123456789)
#获取数据
res  = q.get()
print(res)
