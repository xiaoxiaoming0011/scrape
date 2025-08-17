'''
1.强制等待：time.sleep(3)：不管网页有没有加载完都会等待
2.隐式等待：如果页面元素加载出来了就会往下执行，否则继续等待，知道超过设置时间的最长等待时间
3.显示等待：
    可以去设置等待条件：等待到元素可见，元素可点击
'''

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as Ec
from selenium.webdriver.support.wait import WebDriverWait

# 1.selenium开浏览器
driver = webdriver.Chrome()
# time.sleep(3)
# 打开一个网页
driver.get('https://mail.qq.com/')
time.sleep(3)
# 窗口最大化
driver.maximize_window()
time.sleep(3)
# 隐式等待：
# driver.implicitly_wait(10)
# 显示等待
WebDriverWait(driver, 30, 0.2).until()
# 等待元素可见
# Ec.visibility_of_element_located(By.ID,'switcher_plogin'))
# 等待元素可点击
# Ec.element_to_be_clickable(By.ID,"switcher_plogin")
# )

driver.find_element(By.ID, "switcher_plogin").click()

time.sleep(5)
driver.quit()
