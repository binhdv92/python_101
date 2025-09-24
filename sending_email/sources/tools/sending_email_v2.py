
import email.message
import smtplib

def sending_email(ifrom:str, ito:list, subject:str, body_html:str, smtp_host:str, smtp_port:str):
    msg = email.message.Message()

    msg['Subject'] = subject
    msg['From'] = ifrom
    msg['To'] = ', '.join(ito)
    msg.add_header('Content-Type','text/html')
    msg.set_payload(body_html)

    with open('output_email.eml', 'w') as f:
        f.write(msg.as_string())
    with smtplib.SMTP(smtp_host,smtp_port) as server:
        server.sendmail(msg['From'], msg['To'], msg.as_string())
