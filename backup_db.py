import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import time

email_user = 'setflex@example.com'
email_password = 'CHANGE_ME'
email_send = 'setflex@example.com'

subject = 'backup_db'

msg = MIMEMultipart()
msg['From'] = email_user
msg['To'] = email_send
msg['Subject'] = subject

body = 'bk db'
msg.attach(MIMEText(body,'plain'))

filename='db.sqlite3'
attachment  = open('/home/vivi/setflex/db.sqlite3','rb')
#attachment  = open('/Users/vivi/Code/Setflex2020/db.sqlite3','rb')

part = MIMEBase('application','octet-stream')
part.set_payload((attachment).read())
encoders.encode_base64(part)
part.add_header('Content-Disposition',"attachment; filename= "+filename)

msg.attach(part)
text = msg.as_string()
server = smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login(email_user,email_password)


server.sendmail(email_user,email_send,text)
server.quit()
