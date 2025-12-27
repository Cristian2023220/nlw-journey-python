import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_email(to_addrs, body):
    from_addr = "ti4gtzy52jsg7lnp@ethereal.email"
    login = "ti4gtzy52jsg7lnp@ethereal.email"
    password = "CQk16n1u7NSQGTrW7h"

    msg = MIMEMultipart()
    msg['from'] = "viagens_confirmar@email.com"
    msg['to'] = ', '.join(to_addrs)
    msg['subject'] = "Confirmação de participação na viagem"
    msg.attach(MIMEText(body, 'plain'))

    server = smtplib.SMTP('smtp.ethereal.email', 587)
    server.starttls()
    server.login(login, password)
    text = msg.as_string()

    for email in to_addrs:
        server.sendmail(from_addr, email, text)

    server.quit()
