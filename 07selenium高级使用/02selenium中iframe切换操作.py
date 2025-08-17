import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as Ec
from selenium.webdriver.support.wait import WebDriverWait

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

# 切换到要操作的iframe

driver.switch_to.frame(1)
driver.switch_to.frame('ptlogin_iframe')
# 点击密码登录
driver.find_element(By.ID, "switcher_plogin").click()
driver.find_element(By.ID,'u').send_keys('647829379')
driver.find_element(By.ID,'p').send_keys('tf4895163276yxm@')
#点击登录
driver.find_element(By.ID,'login_button').click()
#切换到默认的html页面


time.sleep(5)
driver.quit()
