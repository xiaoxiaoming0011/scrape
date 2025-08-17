import time
from selenium import webdriver

url = 'https://www.aqistudy.cn/'
options = webdriver.ChromeOptions()                                             # 此步骤很重要，设置为开发者模式，防止被各大网站识别出来使用了Selenium
options.add_experimental_option('excludeSwitches', ['enable-automation'])       # 进行自动化伪装成 开发者模式
options.add_argument("--headless")                                              # 为Chrome配置无头模式
options.add_argument('--disable-javascript')                                    # 禁用javascript
options.add_experimental_option('prefs', {
    # "download.default_directory": 'D:\pdf文件22-1-6',                          # Change default directory for downloads
    "download.prompt_for_download": False,                                      # To auto download the file
    "download.directory_upgrade": True,
    "plugins.always_open_pdf_externally": True,                                 # It will not show PDF directly in chrome 修改谷歌配置 访问pdf文档时总是下载
    "profile.managed_default_content_settings.images": 2,  # 禁止图片加载
    'useAutomationExtension': False
})

# 更换头部
user_agent = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_8_4) " +
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/29.0.1547.57 Safari/537.36"
)
options.add_argument('user-agent=%s ' %user_agent)

driver = webdriver.Chrome(options=options)

a = driver.get(url)

print('地址', driver.current_url)
print('标题', driver.title)

# 对当前页面进行截图
# driver.save_screenshot('../movieinfo/aqistudy.png')
# # 保存页面源码
# with open('../movieinfo/aqistudy.html', 'w', encoding='utf8') as f:
#     f.write(driver.page_source)


time.sleep(20)
driver.quit()


'''
import time

from selenium import webdriver

url = 'https://www.aqistudy.cn/'
opt = webdriver.ChromeOptions()
# 添加防检测的装置
opt.add_argument('--disable-infobars')
opt.add_experimental_option("excludeswitches", ["enable-automation"])
opt.add_experimental_option('useAutomationExtension', False)


driver = webdriver.Chrome()
driver.get(url)

time.sleep(20)
driver.quit()

'''
'''

import time
from selenium import webdriver
opt =webdriver.chromeoptions()
opt.add_argument('--disable-infobars')
opt.add_experimental_option("excludeswitches", ["enable-automation"])
opt.add_experimental_option('useAutomationExtension', False)
driver =webdriver.chrome(options=opt)
# selenium在打开任何页面之前，先运行这个s文件
with open('hide.js') as f:
    driver.execute_cdp_cmd("Page.addscriptToEvaluateonNewDocument",{"source":f.read()})
driver.get('https://www.agistudy.cn/')
time.sleep(2000)
driver.close()
'''
