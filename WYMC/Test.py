import requests # 发送请求用的模块
import json

# 伪装自己
headers={
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36'
}
# 音乐列表
list_url = 'https://music.163.com/#/discover/toplist?id=5453912201'
list_resp = requests.get(list_url, headers=headers)
song_list = json.loads(list_resp.text[12:-2])['data']['lists']
print(song_list)
for i, s in enumerate(song_list):
    print(f'{i+1}----{s.get("SongName")}----{s.get("FileHash")}')
num = input('请输入要下载第几首音乐:')
# 音乐信息的url地址
info_url = f'https://m804.music.126.net/20241008174213/ef9395ea2e1fd3947ab80bec1252b8ef/jdyyaac/obj/w5rDlsOJwrLDjj7CmsOj/33710742320/bffa/5753/0322/2bb6aceb2132e56d99ea34b11d46cb02.m4a?authSecret=000001926b6b16f017e80a3b1932133b={song_list[int(num)-1].get("FileHash")}'
headers2={
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    'Cookie':'kg_mid=a256175cc199d208f8ddb5e3caa0f041;'
}
info_resp = requests.get(info_url, headers=headers2)
# 音乐的url地址
m_url = info_resp.json()['data']['play_url']
# 发送请求到服务器，获取用音乐资源
m_resp = requests.get(m_url, headers=headers)
# 服务器回应的数据——保存数据
with open('zzz.mp3', 'wb') as f:
    f.write(m_resp.content)