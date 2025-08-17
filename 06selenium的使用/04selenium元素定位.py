import time
from selenium import webdriver
from selenium.webdriver.common.by import By
# 1.selenium开浏览器
driver = webdriver.Chrome()
# 打开一个网页
driver.get('https://www.baidu.com/')
time.sleep(3)
# 窗口最大化
driver.maximize_window()
time.sleep(3)

#通过xpath定位页面中的id值为kw的元素
# ele =driver.find_element(By.XPATH,'//*[@id="kw"]')
ele =driver.find_element(By.ID,'kw')

#输入值
ele.send_keys('人大代表')
time.sleep(3)
#点击操作
# ele.click()
#清空列表
ele.clear()
time.sleep(10)




# 关闭浏览器
driver.quit()