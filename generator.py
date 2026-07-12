import random
import string
import sqlite3
def generate_captcha():
    li=[]
    for i in range(2):
       digit=random.randint(0,9)
       li.append(str(digit))
       
    for j in range(2):
       digit=random.randint(97,122)
       ch=chr(digit)
       li.append(ch)
       
    random.shuffle(li)
    captcha='  '.join(li)
    return captcha
 
if __name__=='__main__':
    print(generate_captcha())

# captcha = ""

# for i in range(4):
#    captcha = captcha+random.choice(string.ascii_letters+string.digits)
# print(captcha)

def generate_tables():
    conobj=sqlite3.connect(database="bank.sqlite")
    curobj=conobj.cursor()
    query1="""create table if not exists account(
        acno integer primary key autoincrement,
        name text,
        password text,
        adhar text,
        pan text,
        email text,
        mob text,
        bal float,
        adr text,
        dob text,
        opendate text
      )
      """
    query2='''create table if not exists txn_history(
        acno integer,
        amt float,
        type text,
        upbal float,
        txndate text,
        txnid integer primary key autoincrement 
        )
        '''
    curobj.execute(query1)
    curobj.execute(query2)

    conobj.close()
    # print("tables created")
    
    
def generate_pass():
    password = ""
    for i in range(6):
       password = password+random.choice(
           string.ascii_letters+string.digits)
    # print(captcha)
    return "".join(password)


if __name__=='__main__':
    print(generate_pass())


def generate_otp():
    otp = ""
    for i in range(4):
       otp = otp+random.choice(string.digits)
    return "".join(otp)


if __name__=='__main__':
    print(generate_otp())


