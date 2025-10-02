import os
import requests
from lxml import etree

url = 'http://www.netbian.com/mei'
resp = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'})
resp.encoding = 'gbk'

xp = etree.HTML(resp.text)
img_urls = xp.xpath('//ul/li/a/img/@src')
img_names = xp.xpath('//ul/li/a/img/@alt')

output_dir = './picture-compositing/img_f/'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for u, n in zip(img_urls, img_names):
    print(f'正在下载：图片名：{n}')
    img_resp = requests.get(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'})
    with open(f'{output_dir}{n}.jpg', 'wb') as f:
        f.write(img_resp.content)
