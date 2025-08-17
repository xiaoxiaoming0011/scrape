'''
https://xy183x214x144x6xy2409y8c50yda00y126yy6xy.mcdn.bilivideo.cn:4483/upgcxcode/11/51/1572605111/1572605111_x1-1-100024.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&uipk=5&nbs=1&deadline=1717867964&gen=playurlv2&os=mcdn&oi=1975322230&trid=00009beb6950e33b4ad5bd9f80a1a5831d91u&mid=1619925821&platform=pc&og=cos&upsig=6454af18ca87040f9cb5e9aeb2a83ca0&uparams=e,uipk,nbs,deadline,gen,os,oi,trid,mid,platform,og&mcdnid=50003393&bvc=vod&nettype=0&orderid=0,3&buvid=DE8347CE-512A-F92A-22B9-4D69896BDEC139974infoc&build=0&f=u_0_0&agrr=0&bw=28034&logo=A0020000
https://xy117x158x188x5xy.mcdn.bilivideo.cn:8082/v1/resource/1572605111-1-30232.m4s?agrr=0&build=0&buvid=DE8347CE-512A-F92A-22B9-4D69896BDEC139974infoc&bvc=vod&bw=11007&deadline=1717867964&e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M%3D&f=u_0_0&gen=playurlv2&logo=A0020000&mcdnid=50003393&mid=1619925821&nbs=1&nettype=0&og=cos&oi=1975322230&orderid=0%2C3&os=mcdn&platform=pc&sign=d73979&traceid=trvVMLCHbZahoW_0_e_N&uipk=5&uparams=e%2Cuipk%2Cnbs%2Cdeadline%2Cgen%2Cos%2Coi%2Ctrid%2Cmid%2Cplatform%2Cog&upsig=356bf0521e52fa4f6b0107e2e03e8156
安装视频剪辑库 pip install MoviePy
能把视频和音频合在一起

'''
import functools
from moviepy.editor import ffmpeg_tools
import requests

# headers = {
#     'Referer':'https://www.bilibili.com/video/BV1ay411b7Rq/?spm_id_from=333.1007.tianma.3-4-10.click&vd_source=08d145c68784a0a577c1ead2ef2f5720',
#     "Cookie": "buvid3=DE8347CE-512A-F92A-22B9-4D69896BDEC139974infoc; b_nut=1716593839; _uuid=1CEE9C710-D33A-F810F-32BD-94B28FDAB83F41484infoc; buvid_fp=6055465a821bdb06d6a4ced8fc97a0c0; enable_web_push=DISABLE; buvid4=FB9A316B-585E-2AD4-6FD8-CFCD8BD54C8241253-024052423-yXDMIkhV0yPgXcda4611KQ%3D%3D; DedeUserID=1619925821; DedeUserID__ckMd5=218e2d53a68e7ae6; CURRENT_FNVAL=4048; rpdid=|(um~lJkkkYm0J'u~uY~|||uR; b_lsid=21109FC2B_18FF879E033; bsource=search_google; header_theme_version=CLOSE; home_feed_column=5; bmg_af_switch=1; bmg_src_def_domain=i2.hdslb.com; SESSDATA=53da44f9%2C1733412688%2Cd863d%2A61CjATEtih_E9mxq5m4WlwtByhUJ_8zm8rYMr2eH7JkrleGXdjsqw7Kbuo0gVUoYAMKdkSVmhCOWRmXzBPRUwtM0ZUVjFkM1l5dk9HeGhNLVE1RGl0QndyQV9PQnJNSWdZVUlDOFd2NzNtV2psNmlqRkhoZXRpTkNpWnNJQTFURFpGbE14MW5FQUZnIIEC; bili_jct=4f410900e14d88d7e41c2df6952db4fa; sid=4xm94vc3; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3MTgxMTk5MTIsImlhdCI6MTcxNzg2MDY1MiwicGx0IjotMX0.Tun2ekTY8Uy5POQSDT6LbcJUywyhMCwLEdpi2PLh5uk; bili_ticket_expires=1718119852; browser_resolution=1920-349",
#     "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11"
# }
#
# url1 = 'https://xy183x214x144x6xy2409y8c50yda00y126yy6xy.mcdn.bilivideo.cn:4483/upgcxcode/11/51/1572605111/1572605111_x1-1-100024.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&uipk=5&nbs=1&deadline=1717867964&gen=playurlv2&os=mcdn&oi=1975322230&trid=00009beb6950e33b4ad5bd9f80a1a5831d91u&mid=1619925821&platform=pc&og=cos&upsig=6454af18ca87040f9cb5e9aeb2a83ca0&uparams=e,uipk,nbs,deadline,gen,os,oi,trid,mid,platform,og&mcdnid=50003393&bvc=vod&nettype=0&orderid=0,3&buvid=DE8347CE-512A-F92A-22B9-4D69896BDEC139974infoc&build=0&f=u_0_0&agrr=0&bw=28034&logo=A0020000'
# url2 = 'https://xy117x158x188x5xy.mcdn.bilivideo.cn:8082/v1/resource/1572605111-1-30232.m4s?agrr=0&build=0&buvid=DE8347CE-512A-F92A-22B9-4D69896BDEC139974infoc&bvc=vod&bw=11007&deadline=1717867964&e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M%3D&f=u_0_0&gen=playurlv2&logo=A0020000&mcdnid=50003393&mid=1619925821&nbs=1&nettype=0&og=cos&oi=1975322230&orderid=0%2C3&os=mcdn&platform=pc&sign=d73979&traceid=trvVMLCHbZahoW_0_e_N&uipk=5&uparams=e%2Cuipk%2Cnbs%2Cdeadline%2Cgen%2Cos%2Coi%2Ctrid%2Cmid%2Cplatform%2Cog&upsig=356bf0521e52fa4f6b0107e2e03e8156'
#
# resp1 = requests.get(url1,headers=headers)
# resp2 = requests.get(url2,headers=headers)
#
# with open('../movieinfo/sp1.mp4','wb') as f:
#     f.write(resp1.content)
# with open('../movieinfo/sp2.mp4','wb') as f:
#     f.write(resp2.content)

#将本地的hh2.mp4和hh3.mp4合成为下载文件
ffmpeg_tools.ffmpeg_merge_video_audio('../movieinfo/sp1.mp4','../movieinfo/sp2.mp4','../movieinfo/当年以为天大的事儿，其实啥也不是.mp4')

