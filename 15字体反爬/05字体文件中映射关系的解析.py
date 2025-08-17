from PIL import Image, ImageDraw, ImageFont
from ddddocr import DdddOcr
from fontTools.ttLib import TTFont


class ParserFFontFile:
    def __init__(self, filename):
        fonts = TTFont(filename)
        #获取字符和字形的映射关系
        maps = fonts.getBestCmap()
        self.font_maps = {chr(k):self.str_to_value(chr(k),filename) for  k in maps}

        # 遍历所有的字符
        # print(maps)
        # for k in maps:
        #     key = chr(k,)
        #     print(key)
        #     # 识别字符中字形的内容
        #     value = self.str_to_value(key,filename)
        #     print(key,value)
        #     self.font_maps[key] = value

    def str_to_value(self,unicode, font_file):
        '''识别字符在字体文件中的字形内容'''
        # 创建一张图片（彩色模式为RGB,大小为200*200像素，颜色为红色）
        img = Image.new('RGB', (200, 200), 'red')
        # 创建一个画笔
        draw = ImageDraw.Draw(img)
        # 加载字体文件
        font = ImageFont.truetype(font_file, 100)
        # 使用画笔在图片中写入内容

        draw.text((50, 50), unicode, font=font, fill='white')
        # 保存图片
        # img.save(f'{unicode}.png', format='PNG')

        # # 将PIL图片对象转换为字节流
        # img_byte_arr = io.BytesIO()
        # img.save(img_byte_arr, format='PNG')
        # img_byte_arr = img_byte_arr.getvalue()

        # 实例化DdddOcr
        ocr = DdddOcr()

        # 识别生成图片中的内容
        value = ocr.classification(img)
        print(f"{unicode}:{value}")
        return value

if __name__ == '__main__':
    pff = ParserFFontFile('element-icons.313f7da.woff')
    print(pff.font_maps)
