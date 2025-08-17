import time
from selenium import webdriver
from selenium.webdriver.common.by import By
# 1.selenium开浏览器
driver = webdriver.Chrome()
# 打开一个网页
driver.get('https://liuyan.people.com.cn/login')
time.sleep(3)
# 窗口最大化
driver.maximize_window()
time.sleep(3)
#定位账号输入框、输入账号
driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/main/div/div/div/div[1]/div[2]/main/form/div[1]/div/div/input').send_keys('15785718410')
time.sleep(2)
#定位密码输入框、输入密码
driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/main/div/div/div/div[1]/div[2]/main/form/div[2]/div/div/input').send_keys('5513121')
time.sleep(2)
#点击登录
driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/main/div/div/div/div[1]/div[2]/main/form/div[3]/div/button/span').click()
time.sleep(2)




time.sleep(10)
# 关闭浏览器
driver.quit()