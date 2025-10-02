import os
from PIL import Image

im = Image.open('./picture-compositing/img_f/周也 座位 阅读 美女壁纸.jpg')
w, h = im.size

image_row = 4
image_column = 4

names = os.listdir('./picture-compositing/img_f')

new_img = Image.new('RGB', (image_column * w, image_row * h))
for y in range(image_row):
    for x in range(image_column):
        o_img = Image.open('./picture-compositing/img_f/' + names[image_column * y + x])
        new_img.paste(o_img, (x * w, y * h))
new_img.save('new_img.jpg')
