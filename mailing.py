import gmail
email='ivikasguptaa@gmail.com'

pwd="YOUR_APP_PASSWORD"

def send_acn_cred(uemail,usub,utext):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=uemail,subject=usub,text=utext)
    con.send(msg)

   
def send_close_otp(uemail,usub,utext):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=uemail,subject=usub,text=utext)
    con.send(msg)
 
    
    