from fontTools.ttLib import TTFont
# 解析字体文件
font = TTFont('element-icons.313f7da.woff')
#将字体文件转换为xml文件
font.saveXML('font2.xml')