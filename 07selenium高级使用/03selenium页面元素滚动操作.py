'''
//ul[@class="replyList"]/div[1]

'''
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
while True:
    try:
        time.sleep(random.randint(2, 5))  # 设置随机等待时间
        # 定位查看更多元素
        ele = driver.find_element(By.XPATH, '//ul[@class="replyList"]/div[1]')
        time.sleep(random.randint(2, 5))
        # 滚动
        res = ele.location_once_scrolled_into_view
        print('=========滚动之后的坐标', res)
        ele.click()
    except:
        break

# 提取页面数据
li_list = driver.find_elements(By.XPATH, '//ul[@class="replyList"]/li')
print('数据总数:', len(li_list))
# 遍历所有的li标签元素
for li in li_list:
    title = li.find_element(By.XPATH, './/h1').text
    tims = li.find_element(By.XPATH, './div[2]/div/p').text
    content = li.find_element(By.XPATH, './p/span').text
    print('名称：', title)
    print('时间：', tims)
    print('内容：', content)
# 等待5秒之后关闭
time.sleep(5)
driver.quit()
