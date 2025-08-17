'''ActionChains:鼠标操作类
点击:鼠标左击
double_click:鼠标双击
context_click:鼠标右击
move_to_element:鼠标移动到某个节点
click_and_hold:鼠标左键按下鼠标
move_by_offse:鼠标相对当前位置进行移动
drag_and_drop():在一个位置按下鼠标，到另一个位置释放
release():释放鼠标
'''
import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
driver = webdriver.Chrome()
time.sleep(2)
# 打开一个网页
driver.get('https://www.runoob.com/try/try.php?filename=jqueryui-api-droppable')
# 设置隐式等待：
driver.implicitly_wait(10)
# 窗口最大化
driver.maximize_window()
time.sleep(3)
#切换到frame中
driver.switch_to.frame(driver.find_element(By.XPATH,'//*[@id="iframeResult"]'))
#创建一个鼠标操作对象
ac = ActionChains(driver)
#将鼠标移动到某个元素上(请拖拽我)
ac.move_to_element(driver.find_element(By.ID,'draggable'))
#按下鼠标左键
ac.click_and_hold()
#移动
ac.move_to_element(driver.find_element(By.ID,'droppable'))
#释放鼠标
ac.release()
#执行动作
ac.perform()

# 退出关闭浏览器
time.sleep(5)
driver.quit()
