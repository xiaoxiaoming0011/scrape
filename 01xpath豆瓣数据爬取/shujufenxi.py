import pandas as pd
# df = pd.read_excel('./movieinfo/info.xlsx')
# print(df.info()) #数据类型
# df = df.dropna()#删除缺失值
# print(df.info())
# df.to_excel('./movieinfo/movieinfo_nona.xlsx',index=False)\
df = pd.read_excel('../movieinfo/movieinfo_nona.xlsx')
def clearname(x):
    print(x)
df['电影名字'].apply(clearname)


print(df['电影名字'])