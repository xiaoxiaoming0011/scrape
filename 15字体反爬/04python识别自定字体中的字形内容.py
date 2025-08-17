'''
1.创建一张图片
2.在图片中使用指定的字体写入内容
3.识别图片中的内容
'''
from PIL import Image, ImageDraw, ImageFont
from ddddocr import DdddOcr
import io

# 创建一张图片（彩色模式为RGB,大小为200*200像素，颜色为红色）
img = Image.new('RGB', (200, 200), 'red')
# 创建一个画笔
draw = ImageDraw.Draw(img)
# 加载字体文件
font = ImageFont.truetype('arial.ttf', 100)
# 使用画笔在图片中写入内容
s = '在'
draw.text((50, 50), s, font=font, fill='white')
# 保存图片
img.save(f'{s}.png', format='PNG')

# 将PIL图片对象转换为字节流
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='PNG')
img_byte_arr = img_byte_arr.getvalue()

# 实例化DdddOcr
ocr = DdddOcr()

# 识别生成图片中的内容
value = ocr.classification(img_byte_arr)
print(f"{s}:{value}")
