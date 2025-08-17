'''
1.安装python调用js的三方库
    pip install pyexecjs
2.安装nodejs环境
'''

import execjs


js_code = '''
function add(a,b){
    return a+b
}

function work(){
    return 'python123456'
}
'''
#第一步编译
Js = execjs.compile(js_code)
#调用
res = Js.call('add',100,200)
print(res)
#调用
res = Js.call('work')
print(res)
