import time
from selenium import webdriver
# 1.selenium开浏览器
driver = webdriver.Chrome()
# 打开一个网页
driver.get('https://www.baidu.com/')
time.sleep(3)
# 窗口最大化
driver.maximize_window()
time.sleep(5)
# 刷新页面

driver.refresh()
time.sleep(4)
print('地址', driver.current_url)
print('标题', driver.title)
# 对当前页面进行截图
driver.save_screenshot('../movieinfo/baidu.png')
# 保存页面源码
with open('../movieinfo/baidu.html', 'w', encoding='utf8') as f:
    f.write(driver.page_source)

# 关闭浏览器
driver.quit()
