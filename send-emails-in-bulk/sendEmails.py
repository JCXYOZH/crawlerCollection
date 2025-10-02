import xlrd
import smtplib
from email.mime.text import MIMEText
from email.header import Header

data = xlrd.open_workbook('.xlsx')
sheet = data.sheets()[0]

for i in range(sheet.nrows):
    name = sheet.cell_value(i, 1)
    old_money = sheet.cell_value(i, 2)
    new_money = sheet.cell_value(i, 4)
    smtp_obj = smtplib.SMTP('smtp.qq.com')
    smtp_obj.login('@qq.com', '')
    to_person = '@'
    title = Header('', 'utf-8')
    sender = Header('@qq.com', 'utf-8')
    msg = MIMEText(f'{name}薪资由{old_money}更改为{new_money}', 'html', 'utf-8')
    msg['From'] = sender
    msg['Subject'] = title
    smtp_obj.sendmail('@qq.com', to_person, msg.as_string())
    print(f'{name}的邮件已发送')
