from tkinter import Tk,Label,Frame,Entry,Button,messagebox,Toplevel,simpledialog,filedialog
import time 
from PIL import Image,ImageTk    
import random
from tkinter.ttk import Combobox
import generator
import sqlite3 
import mailing
from tkcalendar import Calendar
from datetime import date
from tkinter.ttk import Style,Treeview,Scrollbar
import os ,shutil,re
import customtkinter as ctk

generator.generate_tables()

list_logos=['logo.jpg','logo1.jpg','logo2.png','logo3.jpg',
           'logo4.jpg','logo5.png']
    
#Create Root Window 
root=Tk()

#making window full screen
root.state("zoomed")
root.resizable(width=False,height=False)
root.configure(bg="#0B3D91") 


#To Update Time After Each 1 sec
def update_time():
    dt=time.strftime("%A,%d-%b-%Y \n⏱️%r")
    lbl_dt.configure(text=dt)
    root.after(1000,update_time)
    

def update_logo():
    logo= random.choice(list_logos)
    img=Image.open(logo).resize((200,160))
    img_pil=ImageTk.PhotoImage(img,master=root)
    lbl_logo.configure(image=img_pil)
    lbl_logo.image=img_pil
    root.after(1000,update_logo)
    
#Forgot Password Function.....  
def fp_frame():
    def call_main_frame():
        frm.destroy()
        main_frame()
    def reset():
        e_acn.delete(0,"end")
        e_email.delete(0,"end")
        e_adhar.delete(0,"end")
        e_acn.focus()
        
    def send_otp():
        uanc=e_acn.get()
        uemail=e_email.get()
        uadhar=e_adhar.get()
        conobj=sqlite3.connect(database='bank.sqlite')
        curobj=conobj.cursor()
        query='select email,password from account where acno=? and email=? and adhar=?'
        curobj.execute(query,(uanc,uemail,uadhar))
        row=curobj.fetchone()
        
        if len(uanc)==0 or len(uemail)==0 or len(uadhar)==0:
            messagebox.showerror("Forgot Password","Empty fields are not allowed")  
            return
        if not re.fullmatch('[a-zA-Z0-9_.]+@[a-zA-Z0-9]+\.[a-zA-Z]+',uemail,):
             messagebox.showerror("Forgot Password","incorrect format of email ") 
             return
          
        if row==None:
             messagebox.showerror("Password Recovery","Record not found")
             return  
        else:
             otp=generator.generate_otp()
             utext=f'''Dear {row[0]},
             Kindly Share OTP= {otp} to recover password of account {uanc} in our bank
            
            Thanks,
             ABC Bank,Delhi
             '''
             conobj.close()
        try:
            mailing.send_close_otp(row[0],"otp to recover password",utext)
            messagebox.showinfo("Account","otp has been sent to your mail")
            attmpt=1
            while attmpt<=3:
                    uopt=simpledialog.askstring('OTP','Enter OTP')
                    if otp==uopt: 
                   
                        messagebox.showinfo("Password Recovery",row[1])
                        break
                    else:
                        messagebox.showerror("Password Recovery","Invalid Otp")
                        attmpt+=1
                        if attmpt==4:
                         messagebox.showerror("Password Recovery","max attemptes completed,you need to restart")
        except:
            msg='''Something went wrong,kindly check 
            connectivity or mail id '''
            messagebox.showerror("Account",msg)
            conobj.close() 
        
        
    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg="#F4F7FC")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    btn_back=Button(frm,text='Back',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=call_main_frame)
    btn_back.place(relx=.0,rely=.0)
    
    lbl_acc_fp=Label(frm,text=' 🔑ACN    ',font=('arial',20,'bold'),bg='orange',fg='white',bd=5)
    lbl_acc_fp.place(relx=.3,rely=.1)
    
    e_acn=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_acn.place(relx=.4,rely=.1)
    e_acn.focus()
    
    lbl_email=Label(frm,text='  Email     ',font=('arial',20,'bold'),bg='white',bd=5)
    lbl_email.place(relx=.3,rely=.2)
    
    e_email=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_email.place(relx=.4,rely=.2)
    
    lbl_adhar_fp=Label(frm,text='  Aadhar  ',font=('arial',20,'bold'),bd=5,bg='green',fg='white')
    lbl_adhar_fp.place(relx=.3,rely=.3)
    
    e_adhar=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_adhar.place(relx=.4,rely=.3)

    btn_otp=Button(frm,text='Sent otp',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=send_otp)
    btn_otp.place(relx=.4,rely=.4)
    
    btn_reset=Button(frm,text='Reset',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=reset)
    btn_reset.place(relx=.5,rely=.4)
    
#Customer Frame..........
def customer_frame(cust_tup):
    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg="#EEF2FF")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75) 
    
    def logout():
      frm.destroy()
      main_frame()
           
   
#Start Function....   
#View Details..........
    def view_details():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
        ifrm.configure(bg="white")
     
        lbl_title_view=Label(ifrm,text='This is View Details Screen',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_title_view.pack()
        
        lbl_details=Label(ifrm,text=details,font=('arial',20,'bold'),fg='black',bg='white')
        lbl_details.pack(pady=20)
    
    conobj=sqlite3.connect(database='bank.sqlite')
    curobj=conobj.cursor()
    query='select * from account where acno=?'
    curobj.execute(query,(cust_tup[0],))
    curobj.fetchone()
    conobj.close()
      
    
    details = f"""\nAccount No : {cust_tup[0]}
\nCustomer Name : {cust_tup[1]}
\nCustomer Email : {cust_tup[5]}
\nCustomer Mobile : {cust_tup[6]}
\nAvailable Balance : {cust_tup[7]}
\nCustomer Address : {cust_tup[8]}
\nAccount Open Date : {cust_tup[10]}"""
    
      
      
#Edit Details.........
    def edit_details():
      ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
      ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
      ifrm.configure(bg="white")
      
      lbl_title_edit=Label(ifrm,text='This is Edit Details Screen',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_title_edit.pack()
       
      conobj=sqlite3.connect(database='bank.sqlite')
      curobj=conobj.cursor()
      query='select * from account where acno=?'
      curobj.execute(query,(cust_tup[0],))
      curobj.fetchone()
      conobj.close() 
   
      def edit_db():
            uname=e_name.get()
            uemail=e_email.get()
            umob=e_mob.get()
            uadr=e_adr.get()
            uadhar=e_adhar.get()
            upan=e_pan.get()
            upass=e_pass.get()
            
            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query='update account set name =?,password=?,adhar=?,mob=?,email=?,pan=?,adr=? where acno=?'
            curobj.execute(query,(uname,upass,uadhar,upan,uemail,umob,uadr,cust_tup[0]))
            conobj.commit()
            conobj.close()
            messagebox.showinfo('Edit Details','Details Updated Successfull')
        
             
      lbl_name=Label(ifrm,text='Name',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_name.place(relx=.1,rely=.10)
        
      e_name=Entry(ifrm,bd=5,font=('arial',15))
      e_name.focus()
      e_name.place(relx=.1,rely=.18)
        
      lbl_email=Label(ifrm,text='Email',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_email.place(relx=.1,rely=.3)
        
      e_email=Entry(ifrm,bd=5,font=('arial',15))
      e_email.place(relx=.1,rely=.37)
        
      lbl_mob=Label(ifrm,text='Phone No',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_mob.place(relx=.1,rely=.5)
        
      e_mob=Entry(ifrm,bd=5,font=('arial',15))
      e_mob.place(relx=.1,rely=.57)
        
      lbl_adr=Label(ifrm,text='Adress',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_adr.place(relx=.55,rely=.48)
        
      e_adr=Entry(ifrm,bd=5,font=('arial',15))
      e_adr.place(relx=.55,rely=.55)
        
      lbl_adhar=Label(ifrm,text='Aadhar Card',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_adhar.place(relx=.55,rely=.10)
        
      e_adhar=Entry(ifrm,bd=5,font=('arial',15))
      e_adhar.place(relx=.55,rely=.18)
        
      lbl_pan=Label(ifrm,text='Pan No',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_pan.place(relx=.55,rely=.3)
        
      e_pan=Entry(ifrm,bd=5,font=('arial',15))
      e_pan.place(relx=.55,rely=.37)
        
        
      lbl_pass=Label(ifrm,text='Password',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_pass.place(relx=.55,rely=.66)
        
      e_pass=Entry(ifrm,bd=5,font=('arial',15))
      e_pass.place(relx=.55,rely=.73)
      
         
      e_name.insert(0,cust_tup[1])
      e_email.insert(0,cust_tup[5]) 
      e_mob.insert(0,cust_tup[6])
      e_pan.insert(0,cust_tup[4])
      e_adhar.insert(0,cust_tup[3])
      e_adr.insert(0,cust_tup[8])
      e_pass.insert(0,cust_tup[2])
      
        
      btn_update=Button(frm,text='update',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=edit_db)
      btn_update.place(relx=.40,rely=.75)
        
      btn_reset=Button(frm,text='Reset',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=logout)
      btn_reset.place(relx=.50,rely=.75)
   
   
#Deposit Amt.........
    def desposit_amt():
      ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
      ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
      ifrm.configure(bg="white") 
    
      def deposit_db():
          uamt=float(e_amt.get())

          conobj=sqlite3.connect(database='bank.sqlite')
          curobj=conobj.cursor()

          query='select bal from account where acno=?'
          curobj.execute(query,(cust_tup[0],))
          ubal=curobj.fetchone()[0]

          query1='update account set bal=bal+? where acno=?'
          curobj.execute(query1,(uamt,cust_tup[0]))

          query2='insert into txn_history(acno,amt,type,upbal,txndate) values(?,?,?,?,?)'
          curobj.execute(query2,(cust_tup[0],uamt,'CR.',ubal+uamt,time.strftime("%d-%m-%y %r")))

          conobj.commit()
          conobj.close()

          messagebox.showinfo("Deposit",f"Amount {uamt} Deposited\nUpdated Bal : {ubal+uamt}")
        
      lbl_title_deposit=Label(ifrm,text='This is Deposit Amount Screen',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_title_deposit.pack()
      
      lbl_amt=Label(ifrm,text='Amount',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_amt.place(relx=.28, rely=.2)
      
      e_amt=Entry(ifrm,font=('arial',20,'bold'),bd=5)
      e_amt.place(relx=.4,rely=.2)
      
      btn_deposit=Button(ifrm,text='Deposit',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=deposit_db)
      btn_deposit.place(relx=.4,rely=.36)
        
        

#Withdraw Amt.........
    def withdraw_amt():
      ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
      ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
      ifrm.configure(bg="white")    
       
      lbl_title_withdraw=Label(ifrm,text='This is Withdraw Amount Screen',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_title_withdraw.pack()
           
      def withdraw_db():
            uamt=float(e_amt.get())
            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()

            query='select bal from account where acno=?'
            curobj.execute(query,(cust_tup[0],))
            ubal=curobj.fetchone()[0]

            if ubal>=uamt:

                query1='update account set bal=bal-? where acno=?'
                curobj.execute(query1,(uamt,cust_tup[0]))

                query2='insert into txn_history(acno,amt,type,upbal,txndate) values(?,?,?,?,?)'
                curobj.execute(query2,
                            (cust_tup[0],uamt,'DB.',
                                ubal-uamt,time.strftime("%d-%m-%y %r")))

                conobj.commit()
                conobj.close()

                messagebox.showinfo("Withdraw",
                                    f"Amount {uamt} Withdraw\nUpdated Bal:{ubal-uamt}")

            else:
                conobj.close()
                messagebox.showerror("Withdraw",
                                    f"Insufficient Balance : {ubal}")
    
      lbl_amt=Label(ifrm,text='Amount',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_amt.place(relx=.28, rely=.2)
      
      e_amt=Entry(ifrm,font=('arial',20,'bold'),bd=5)
      e_amt.place(relx=.4,rely=.2)
      
      btn_withdraw=Button(ifrm,text='Withdraw',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=withdraw_db)
      btn_withdraw.place(relx=.4,rely=.36)
 
 #Transfer Amt.........
    def transfer_amt():
      ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
      ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
      ifrm.configure(bg="white")
       
      def transfer_db():
          toacn=e_to.get()
          uamt=float(e_amt.get())
           
          conobj=sqlite3.connect(database='bank.sqlite')
          curobj=conobj.cursor()

          query='select bal from account where acno=?'
          curobj.execute(query,(toacn,))
          to_details=curobj.fetchone()[0]
          conobj.close()
          
          if to_details==None: 
             messagebox.showerror("transfer",
                                    f"To ACN does not exist : {toacn}")
             return
           
          conobj=sqlite3.connect(database='bank.sqlite')
          curobj=conobj.cursor()

          query='select bal from account where acno=?'
          curobj.execute(query,(cust_tup[0],))
          ubal=curobj.fetchone()[0]

          if ubal>=uamt:

             query1='update account set bal=bal-? where acno=?'
             curobj.execute(query1,(uamt,cust_tup[0]))
              
             query2='update account set bal=bal+? where acno=?'
             curobj.execute(query2,(uamt,toacn))
              
             query3='insert into txn_history(acno,amt,type,upbal,txndate) values(?,?,?,?,?)'
             curobj.execute(query3,
                            (cust_tup[0],uamt,'DB.',
                                ubal-uamt,time.strftime("%d-%m-%y %r")))
             
             query4='insert into txn_history(acno,amt,type,upbal,txndate) values(?,?,?,?,?)'
             curobj.execute(query4,
                            (toacn,uamt,'CR.',
                                ubal+uamt,time.strftime("%d-%m-%y %r")))

             conobj.commit()
             conobj.close()

             messagebox.showinfo("Transfer",
                                    f"Amount {uamt} Transfer\nUpdated Bal:{ubal-uamt}")

          else:
             conobj.close()
             messagebox.showerror("Transfer",
                                    f"Insufficient Balance : {ubal}")
    
          
          
          
      lbl_title_transfer=Label(ifrm,text='This is Transfer Amount Screen',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_title_transfer.pack()
      
      lbl_to=Label(ifrm,text='To Amount',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_to.place(relx=.28, rely=.2)
      
      e_to=Entry(ifrm,font=('arial',20,'bold'),bd=5)
      e_to.place(relx=.4,rely=.2)
      
      lbl_amt=Label(ifrm,text='Amount',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_amt.place(relx=.28, rely=.3)
      
      e_amt=Entry(ifrm,font=('arial',20,'bold'),bd=5)
      e_amt.place(relx=.4,rely=.3)
      
      btn_transfer=Button(ifrm,text='Transfer',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=transfer_db)
      btn_transfer.place(relx=.4,rely=.46)
      
      
           
  
 #View History.........
    def view_history():
      ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
      ifrm.place(relx=.15, rely=.17, relwidth=.8, relheight=.7)
      ifrm.configure(bg="white")  
        
      lbl_title_view_his=Label(ifrm,text='This is View History Screen',font=('arial',20,'bold'),fg='black',bg='white')
      lbl_title_view_his.pack()
      
      conobj=sqlite3.connect(database='bank.sqlite')
      curobj=conobj.cursor()
      query="select * from txn_history where acno=?"  
      curobj.execute(query,(cust_tup[0],))
      txn_date=curobj.fetchall()
      conobj.close()
      
      tv=Treeview(ifrm)
      tv.place(relx=.1,rely=.1,relheight=.8,relwidth=.8)
      
      style=Style()
      style.configure("Treeview.Headling",font=('arial',10,'bold'),fb='brown')
    
      scroll=Scrollbar(ifrm,orient='vertical',command=tv.yview)
      scroll.place(relx=.9,rely=.1,relheight=.8)
      tv.configure(yscrollcommand=scroll.set)
      
      tv['columns']=('txn date','txn amount','txn type','updated bal')
      
# Columns
      tv.column('txn date',width=180,anchor='center')
      tv.column('txn amount',width=120,anchor='center')
      tv.column('txn type',width=100,anchor='center')
      tv.column('updated bal',width=120,anchor='center')

# Headings
      tv.heading('txn date',text='Transaction Date')
      tv.heading('txn amount',text='Amount')
      tv.heading('txn type',text='Type')
      tv.heading('updated bal',text='Updated Balance')
      
      tv['show']='headings'     
      for row in txn_date:
          tv.insert('','end',values=(row[4],row[1],row[2],row[3]))
     
#Update Profile Pic 
      
    def update_pic():
      filepath=filedialog.askopenfilename()
      shutil.copy(filepath,f'{cust_tup[0]}.jpg')
      img_profile=Image.open(f'{cust_tup[0]}.jpg').resize((200,150))
      img_profilpil=ImageTk.PhotoImage(img_profile,master=root)
      lbl_profile.config(image=img_profilpil)
      lbl_profile.image=img_profilpil
      
#Customer Welcome..........       
    lbl_wel=Label(frm,text=f'Welcome >> {cust_tup[1]}',font=('arial',20,'bold'),fg='black',bg='#EEF2FF')
    lbl_wel.place(relx=.0,rely=.0)
    
    btn_logout=Button(frm,text='Logout',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=logout)
    btn_logout.place(relx=.90,rely=.0)
    
    if os.path.exists(f'{cust_tup[0]}.jpg'):
         img_profile=Image.open(f'{cust_tup[0]}.jpg').resize((200,150))
    else:
         img_profile=Image.open('default.jpg').resize((200,150))
    img_profilpil=ImageTk.PhotoImage(img_profile,master=root)
    lbl_profile=Label(frm,image=img_profilpil)
    lbl_profile.image=img_profilpil
    lbl_profile.place(relx=0,rely=.05)
    
    btn_update_pic=Button(frm,text='🔄',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',width=15,command=update_pic)
    btn_update_pic.place(relx=.16,rely=.2)   
    
    
    btn_details=Button(frm,text='View Details',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',width=15,command=view_details)
    btn_details.place(relx=.0,rely=.3)   
        
    btn_edit=Button(frm,text='Edit Details',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',width=15,command=edit_details)
    btn_edit.place(relx=.0,rely=.4)    
    
    btn_deposit=Button(frm,text='Deposit Amt',font=('arial',18,'bold'),bd=5,bg='red',fg='white',width=15,command=desposit_amt)
    btn_deposit.place(relx=.0,rely=.5) 
        
    btn_withdraw=Button(frm,text='Withdraw Amt',font=('arial',18,'bold'),bd=5,bg='green',fg='white',width=15,command=withdraw_amt)
    btn_withdraw.place(relx=.0,rely=.6)
        
    btn_transfer=Button(frm,text='Transfer Amt',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',width=15,command=transfer_amt)
    btn_transfer.place(relx=.0,rely=.7)             
  
    btn_history=Button(frm,text='View History',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',width=15,command=view_history)
    btn_history.place(relx=.0,rely=.8) 
        
 #Admin Frame Function......   
def admin_frame():
    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg = "#F4F8FC")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75) 
    
    def logout():
        frm.destroy()
        main_frame()
        
#Open Function......
    def open():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1, rely=.17, relwidth=.8, relheight=.7)
        ifrm.configure(bg="white")
        
        def save():
             uname=e_name.get()
             uemail=e_email.get()
             umob=e_mob.get()
             uadr=e_adr.get()
             uadhar=e_adhar.get()
             upan=e_pan.get()
             udob=e_dob.get()
             ubal=0
             upass=generator.generate_pass()
             uopendate=time.strftime("%d-%b-%y %r")
             
             conobj=sqlite3.connect(database="bank.sqlite")
             curobj=conobj.cursor()
             query='insert into account values(?,?,?,?,?,?,?,?,?,?,?)'
             curobj.execute(query,(None,uname,upass,uadhar,upan,uemail,umob,ubal,uadr,udob,uopendate))
             conobj.commit()
             conobj.close()
             messagebox.showinfo('Account','Account Open Successfull')
             e_name.delete(0,'end')
             e_email.delete(0,'end')
             e_mob.delete(0,'end')
             e_pan.delete(0,'end')
             e_adhar.delete(0,'end')
             e_adr.delete(0,'end')
             e_dob.delete(0,'end')
             
             
             conobj=sqlite3.connect(database="bank.sqlite")
             curobj=conobj.cursor()
             query='select max(acno) from account'
             curobj.execute(query)
             uacn=curobj.fetchone()[0]
             
             usub="Acount Opened in ABC Bank"
             utext=f'''Dear {uname},
             We have successfully opened your account in our bank
             your Account={uacn}
             your pasword={upass}
             
             Thanks,
             ABC Bank,Delhi
             '''
             try:
                 mailing.send_acn_cred(uemail,usub,utext)
             except:
                 msg='''Something went wrong,kindly check 
                 connectivity or mail id '''
                 messagebox.showerror("Account",msg)
             
        def reset_admin():
            e_name.delete(0, 'end')
            e_email.delete(0, 'end')
            e_mob.delete(0, 'end')
            e_adr.delete(0, 'end')
            e_adhar.delete(0, 'end')
            e_pan.delete(0, 'end')
            e_dob.delete(0, 'end')
            e_name.focus()      
                  
             
        lbl_title=Label(ifrm,text='This is Open Account Screen',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_title.pack()
        
        lbl_name=Label(ifrm,text='Name',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_name.place(relx=.1,rely=.10)
        
        e_name=Entry(ifrm,bd=5,font=('arial',15))
        e_name.focus()
        e_name.place(relx=.1,rely=.18)
        
        lbl_email=Label(ifrm,text='Email',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_email.place(relx=.1,rely=.3)
        
        e_email=Entry(ifrm,bd=5,font=('arial',15))
        e_email.place(relx=.1,rely=.37)
        
        lbl_mob=Label(ifrm,text='Phone No',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_mob.place(relx=.1,rely=.5)
        
        e_mob=Entry(ifrm,bd=5,font=('arial',15))
        e_mob.place(relx=.1,rely=.57)
        
        lbl_adr=Label(ifrm,text='Adress',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_adr.place(relx=.1,rely=.68)
        
        e_adr=Entry(ifrm,bd=5,font=('arial',15))
        e_adr.place(relx=.1,rely=.75)
        
        lbl_adhar=Label(ifrm,text='Aadhar Card',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_adhar.place(relx=.55,rely=.10)
        
        e_adhar=Entry(ifrm,bd=5,font=('arial',15))
        e_adhar.place(relx=.55,rely=.18)
        
        lbl_pan=Label(ifrm,text='Pan No',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_pan.place(relx=.55,rely=.3)
        
        e_pan=Entry(ifrm,bd=5,font=('arial',15))
        e_pan.place(relx=.55,rely=.37)
        
        lbl_dob=Label(ifrm,text='Date Of Birth',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_dob.place(relx=.55,rely=.5)
        
 # Function to open the calendar
        def open_calendar():
          top = Toplevel(ifrm)
          top.title("Select Date")
          top.geometry("250x250+750+600")
          top.grab_set()      # Make the calendar modal

 # Calendar Widget
          cal = Calendar(top,
          selectmode='day',
          year=date.today().year,
          month=date.today().month,
          day=date.today().day,
          date_pattern='dd-mm-yyyy'
           )
          cal.pack(pady=10)

 # Function to get selected date
          def pick_date():
            selected = cal.get_date()
            e_dob.delete(0, "end")
            e_dob.insert(0, selected)
            top.destroy()

          Button(
            top,
            text="Select",
            command=pick_date
             ).pack(pady=5)
        
        e_dob=Entry(ifrm,bd=5,font=('arial',15))
        e_dob.place(relx=.55,rely=.57)
        btn = Button(ifrm, text="📅",command=open_calendar)
        btn.place(relx=.55,rely=.65)
        
        btn_save=Button(frm,text='Save',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=save)
        btn_save.place(relx=.40,rely=.72)
        
        btn_reset=Button(frm,text='Reset',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=reset_admin)
        btn_reset.place(relx=.50,rely=.72)
         
          
        
    def close():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1, rely=.17, relwidth=.8, relheight=.7)
        ifrm.configure(bg="white")
        
        def send_otp():
            uacn=e_acn.get()
            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            query='select email,password from account where acno=?'
            curobj.execute(query,(uacn,))
            row=curobj.fetchone()
            
            if row==None:
                messagebox.showerror("View","Record not found")
                
            else:
                otp=generator.generate_otp()
                utext=f'''Dear {row[0]},
                Kindly Share OTP= {otp} with bank to close your account in our bank
            
                Thanks,
                ABC Bank,Delhi
                 '''
                conobj.close()
                try:
                   mailing.send_close_otp(row[0],"otp to closs account",utext)
                   messagebox.showinfo("Account","otp has been sent to customer mail")
                   attmpt=1
                   while attmpt<=3:
                       uopt=simpledialog.askstring('OTP','Enter OTP')
                       if otp==uopt:
                          conobj=sqlite3.connect(database="bank.sqlite")
                          curobj=conobj.cursor()
                          query="delete from account where acno=?"
                          curobj.execute(query,(uacn,))
                          conobj.commit()
                          conobj.close()
                          messagebox.showerror("Close","Account closed!")
                          break
                       else:
                          messagebox.showerror("Close","Invalid Otp")
                          attmpt+=1
                          if attmpt==4:
                           messagebox.showerror("close","max attemptes completed,you need to restart")
                except:
                    msg='''Something went wrong,kindly check 
                    connectivity or mail id '''
                    messagebox.showerror("Account",msg)
                conobj.close() 
        
        lbl_title=Label(ifrm,text='This is Close Account Screen',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_title.pack()
        
        
        lbl_acn=Label(ifrm,text='Account',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_acn.place(relx=.3,rely=.2)
        
        e_acn=Entry(ifrm,bd=5,font=('arial',15))
        e_acn.focus()
        e_acn.place(relx=.4,rely=.2)
        
        btn_sntotp=Button(frm,text='Sent otp',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=send_otp)
        btn_sntotp.place(relx=.49,rely=.4)
         
        
    def view():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1, rely=.17, relwidth=.8, relheight=.7)
        ifrm.configure(bg="white")
        
        def view_customer():
            uacn=e_acn.get()
            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            query='select * from account where acno=?'
            curobj.execute(query,(uacn,))
            row=curobj.fetchone()
            
            if row==None:
                messagebox.showerror("View","Record not found")
                
            else:
                msg=f'''
              {'Name':<15}: {row[1]}
              {'Balance':<15}: {row[7]}
              {'Mobile':<15}: {row[6]}
              {'Email':<15}: {row[5]}
              {'Open Date':<15}: {row[10]}
              {'Aadhar':<15}: {row[3]}
              '''
                messagebox.showinfo("View",msg)
                conobj.close() 
                
        lbl_title=Label(ifrm,text='This is View Account Screen',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_title.pack()
        
        
        lbl_acn=Label(ifrm,text='Account',font=('arial',20,'bold'),fg='black',bg='white')
        lbl_acn.place(relx=.3,rely=.2)
        
        e_acn=Entry(ifrm,bd=5,font=('arial',15))
        e_acn.focus()
        e_acn.place(relx=.4,rely=.2)
        
        btn_view=Button(frm,text='View',font=('arial',15,'bold'),bd=5,bg='#2563EB',fg='white',command=view_customer,width=5)
        btn_view.place(relx=.49,rely=.4)
        
        
    lbl_wel=Label(frm,text='Welcome Admin',font=('arial',20,'bold'),fg='white',bg='#1E293B')
    lbl_wel.place(relx=.0,rely=.0)
    
    btn_logout=Button(frm,text='Logout',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=logout)
    btn_logout.place(relx=.90,rely=.0)
    
    btn_open=Button(frm,text='Open Account',font=('arial',18,'bold'),bd=5,bg='green',fg='white',command=open)
    btn_open.place(relx=.2,rely=.1)
    
    btn_close=Button(frm,text='Close Account',font=('arial',18,'bold'),bd=5,bg='red',fg='white',command=close)
    btn_close.place(relx=.4,rely=.1)
    
    btn_view=Button(frm,text='View Account',font=('arial',18,'bold'),bd=5,bg='#2563EB',fg='white',command=view)
    btn_view.place(relx=.6,rely=.1)
    
    
    
#main frame funtion.....   
def main_frame():
    
    #Refresh captchar.....
    def refresh_captcha():
        nonlocal gen_captcha
        gen_captcha=generator.generate_captcha()
        lbl_captcha.config(text=gen_captcha)
        
    def call_fp_frame():
        frm.destroy()
        fp_frame() 
        
    def reset_login():
        e_acn.delete(0, 'end')
        e_pass.delete(0, 'end')
        e_captcha.delete(0, 'end')
        refresh_captcha()
        e_acn.focus()      
            
    def login():
       utype=cb_user.get()
       uacn=e_acn.get()
       upass=e_pass.get()
       ucaptcha=e_captcha.get()
       
       if len(uacn)==0:
           messagebox.showerror('Login',"ACN can't be empty ")
           return
       if len(upass)==0:
           messagebox.showerror("Login","Pass can't be empty")
           return
       
       if ucaptcha.replace(" ","") != gen_captcha.replace(" ",""):
        messagebox.showerror("Login","Invalid Captcha")
        return
       
       if utype=="Admin" and uacn=='-1' and upass=='Admin':
           frm.destroy()
           admin_frame()
           return 
       
       elif utype=="Customer":
           conobj=sqlite3.connect(database="bank.sqlite")
           curobj=conobj.cursor()
           query='select * from account where acno=? and password=?'
           curobj.execute(query,(uacn,upass))
           cust_tup=curobj.fetchone()
           
           conobj.close()
           if cust_tup==None:
              messagebox.showerror('Login','Invalid ACN/Pass')
           else:
              frm.destroy()
              customer_frame(cust_tup)
       else:
           messagebox.showerror('Login','Invalid User Type')
        
#Frame.............
     
    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg='#FAFAF7')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
#Admin Frame.......

    # frmm = Frame(frm, bg="#D5E4F0", bd=2, relief="raised")
    # frmm.place(relx=.5, rely=.5, relwidth=.50, relheight=.98, anchor='center')

    frmm = ctk.CTkFrame( frm,corner_radius=30,fg_color="#ffffff",border_width=2,
    border_color="#000000")
    frmm.place(relx=.5, rely=.5, relwidth=.50, relheight=.98, anchor="center")


    lbl_acc=Label(frmm,text='🔑Account no',font=('arial',20,'bold'),bg="#0B3D91",fg='white')
    lbl_acc.place(relx=.19,rely=.1)
    
    e_acn=Entry(frmm,font=('arial',20,'bold'),bd=5)
    e_acn.place(relx=.4,rely=.1)
    e_acn.focus()

    lbl_pass=Label(frmm,text=' Password   ',font=('arial',20,'bold'),bg="#0B3D91",fg='white')
    lbl_pass.place(relx=.21,rely=.2)
    
    e_pass=Entry(frmm,font=('arial',20,'bold'),bd=5,show='*')
    e_pass.place(relx=.4,rely=.2)
    
    lbl_user=Label(frmm,text='  Username  ',font=('arial',20,'bold'),bg="#0B3D91",fg='white')
    lbl_user.place(relx=.21,rely=.3)

    cb_user=Combobox(frmm,values=['Customer','Admin'],font=('arial',20,'bold'))
    cb_user.current(0)
    cb_user.place(relx=.4,rely=.3)
    
    gen_captcha=generator.generate_captcha()
    lbl_captcha=Label(frmm,text=gen_captcha,width=16,font=('Monaco',20,'bold'),bg="#3C5D79",fg='white')
    lbl_captcha.place(relx=.4,rely=.4)

    lbl_user_captcha=Label(frmm,text='    Captcha   ',font=('arial',20,'bold'),bg="#0B3D91",fg='white')
    lbl_user_captcha.place(relx=.21,rely=.5)
    
    e_captcha=Entry(frmm,font=('arial',20,'bold'),bd=5,)
    e_captcha.place(relx=.4,rely=.5)
    
    btn_refresh=Button(frmm,text='🔄',font=('arial',15),command=refresh_captcha)
    btn_refresh.place(relx=.69,rely=.4)
    
    btn_login=Button(frmm,text='↪ Login',font=('arial',15,'bold'),bd=5,bg='#1565C0',fg="white",activebackground="#0D47A1",command=login)
    btn_login.place(relx=.40,rely=.6)
    
    btn_reset=Button(frmm,text='⟳ Reset',font=('arial',15,'bold'),bd=5,bg="#6C757D",fg="white",command=reset_login)
    btn_reset.place(relx=.61,rely=.6)
    
    btn_forgot=Button(frmm,text='🔒 Forgot',font=('arial',15,'bold'),bd=5,width=24,bg="#00897B",
    fg="white",command=call_fp_frame)
    btn_forgot.place(relx=.40,rely=.7)

#Header Title......

lbl_title=Label(root,text="BANK AUTOMATION",fg='white',
                font=('arial',35,'bold'),bg="#0B3D91")
lbl_title.place(relx=0.5, rely=0.05, anchor="center")

#subtitle..........
lbl_subtitle=Label(root,text="Secure Banking • Trusted Always",fg='white',
                font=('italic',12,'bold'),bg="#0B3D91")
lbl_subtitle.place(relx=0.5, rely=0.09, anchor="n")

dt=time.strftime("%A,%d-%b-%Y %r")
lbl_dt=Label(root,text='',
                font=('arial',20,'bold'),bg="#0B3D91",fg='white')
lbl_dt.place(relx=0.99, rely=0.02, anchor="ne")

update_time()

#Open Images From Tk......
img=Image.open('logo.jpg').resize((200,160))
img_pil=ImageTk.PhotoImage(img,master=root)
lbl_logo=Label(root,image=img_pil)
lbl_logo.place(x=0,y=0)
update_logo()

#Center......
lbl_footer1=Label(root,text='Developed by: Vikas Gupta\n📞8700771589',fg='white',
                  font=('arial',18,'bold'),bg="#0B3D91")
# lbl_footer1.pack(side='bottom')
lbl_footer1.place(relx=0.5, rely=0.98, anchor='s')

#Right......
lbl_footer2=Label(root,text='🔒 Secure Banking\n⚡ Fast • Safe • Reliable',fg='white',
                  font=('arial',18,'bold'),bg="#0B3D91")
# lbl_footer2.pack(side='right', padx=30, pady=8)
lbl_footer2.place(relx=0.99, rely=0.98, anchor='se')


#Left.......
lbl_footer3=Label(root,text='© 2026 All Rights Reserved\nVersion 1.0',fg='white',
                  font=('arial',18,'bold'),bg="#0B3D91")
# lbl_footer3.pack(side='left',padx=20,pady=10)
lbl_footer3.place(relx=0.01, rely=0.98, anchor='sw')
main_frame()


root.mainloop()
