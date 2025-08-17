import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
time.sleep(2)
# 打开一个网页
driver.get(
    'https://liuyan.people.com.cn/threads/list?checkStatus=0&fid=1325&formName=%E8%B4%B5%E9%98%B3%E5%B8%82%E5%A7%94%E4%B9%A6%E8%AE%B0%E8%83%A1%E5%BF%A0%E9%9B%84&position=0&province=35&city=419&saveLocation=35&pForumNames=%E8%B4%B5%E5%B7%9E%E7%9C%81&pForumNames=%E8%B4%B5%E9%98%B3%E5%B8%82')
# 设置隐式等待：
driver.implicitly_wait(10)
# 窗口最大化
driver.maximize_window()
time.sleep(3)
for i in range(5):
    time.sleep(random.randint(1,3))
    js = 'window.scrollBy(0,{})'.format(random.randint(100,500))
    #通过driver对象执行js代码
    driver.execute_script(js)
time.sleep(5)
driver.quit()