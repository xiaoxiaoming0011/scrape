
'''
字体反爬的破解
    1.需要找到Unicode字符和字形的映射关系
    需要解析字体文件
    需要使用fontTools这个工具库 pip install fontTools

    需要将字体文件通过fontTools转换为xml文件，xml文档记录字体和字形的映射关系
       <!--记录了字体文字的 字符 和  字形名称
        code是字符 name是字形的名称-->

'''
res = '200-300/天'
print(chr(0x6211))