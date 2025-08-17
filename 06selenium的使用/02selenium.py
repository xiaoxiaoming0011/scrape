'''
1.打开浏览器
2.访问要爬取的网页
3.获取页面的数据

安装 pip install selenium

'''
import time

from selenium import webdriver

# 1.selenium开浏览器

driver = webdriver.Chrome()

url = 'https://liuyan.people.com.cn/threads/list?checkStatus=0&fid=1325&formName=%E8%B4%B5%E9%98%B3%E5%B8%82%E5%A7%94%E4%B9%A6%E8%AE%B0%E8%83%A1%E5%BF%A0%E9%9B%84&position=0&province=35&city=419&saveLocation=35&pForumNames=%E8%B4%B5%E5%B7%9E%E7%9C%81&pForumNames=%E8%B4%B5%E9%98%B3%E5%B8%82'
# 2.打开操作页面
driver.get(url)
time.sleep(10)
# 3.获取页面数据
html = driver.page_source
print(html)

# 4.退出
driver.quit()

