import requests
import os
from queue import Queue, Empty
from concurrent.futures.thread import ThreadPoolExecutor


class MP3Spider:
    url = 'https://www.myfreemp3.com.cn/'
    header = {
        'User-Agent': 'MQQBrowser/26 Mozilla/5.0 (Linux; U; Android 2.3.7; zh-cn; MB200 Build/GRJ22; CyanogenMod-7) AppleWebKit/533.1 (KHTML, like Gecko) Version/4.0 Mobile Safari/533.1',
        'X-Requested-With': 'XMLHttpRequest'
    }
    # 保存歌曲列表信息的队列
    music_list_queue = Queue()
    # 保存下载地址的队列
    download_url_queu = Queue()

    def get_music_list(self, name, page):
        '''
        :param name: 要下载的歌手名字
        :param page:要下载的页数
        :return:
        '''
        params = {
            'input': name,
            'filter': 'name',
            'page': page,
            'type': 'netease'
        }

        # 发送POST请求
        res = requests.post(self.url, data=params, headers=self.header)
        response_json = res.json()  # 解析JSON响应
        print(response_json)

        datas = res.json()['data']['list']
        # 判断是否寻找周杰伦这个文件夹，没有则创建
        if not os.path.isdir(name):
            os.mkdir(name)
        # self.parser_data(name, datas)
        # 将要提取的的数据加入列表里面music_list_queue
        self.music_list_queue.put(name, datas)

    def parser_data(self):
        '''
        :param name: 要下载的歌手名字
        :param datas:歌曲信息列表
        :return:
        '''
        while True:
            try:
                name, datas = self.music_list_queue.get(timeout=2)
            except Empty:
                break
            # 遍历歌曲信息
            for i in datas:
                # title = jsonpath(i,'$.title')
                # 歌曲名称
                title = i.get('title')
                # 歌手信息
                author = i.get('author')
                # 歌词
                lrc = i.get('lrc')
                # 图片
                img_url = i.get('pic')
                # 歌曲的下载地址
                mp3_url = i.get('url')
                # print(title, author, lrc, img_url, mp3_url)
                # 在歌手文件夹下面创建一个和歌曲同名的文件夹
                file_path = '{}/{}'.format(name, title)
                if not os.path.isdir(file_path):
                    os.mkdir(file_path)
                else:
                    print('该歌曲已经下载')

                file_name = '{}/{}'.format(file_path, title)
                # self.save_data(file_name, lrc, img_url, mp3_url)
                # 将提取出来的要保存的数据加入download_url_queu
                self.download_url_queu.put((self, file_name, lrc, img_url, mp3_url))

    def save_data(self):
        '''储存函数'''
        while True:
            try:
                file_name, lrc, img_url, mp3_url = self.download_url_queu.get(timeout=2)
            except Empty:
                break
            # 保存歌词为文件
            with open(f'{file_name}.txt', 'w', encoding='utf8') as f:
                f.write(lrc)
            # 下载歌曲图片保存为文件
            response = requests.get(img_url)
            with open(f'{file_name}.jpg', 'wb') as f:
                f.write(response.content)
            # 下载MP3歌曲文件
            responses = requests.get(mp3_url)
            with open(f'{file_name}.mp3', 'wb') as f:
                f.write(response.content)
            print('------------歌曲下载成功-------------')



if __name__ == '__main__':
    mp3 = MP3Spider()
    with ThreadPoolExecutor(max_workers=5)as tp:
        #开启一个线程去获取歌曲的列表
        tp.submit(mp3.get_music_list,'周杰伦',1)
    # mp3.get_music_list('周杰伦', 1)
        #开启一个线程去解析歌曲信息
        tp.submit(mp3.parser_data)
        #开启三个线程去存储数据
        tp.submit(mp3.save_data)
        tp.submit(mp3.save_data)
        tp.submit(mp3.save_data)
