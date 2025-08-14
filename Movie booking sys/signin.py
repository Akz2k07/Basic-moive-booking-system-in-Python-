from tkinter import *
from PIL import ImageGrab,ImageTk,Image
from tkinter import messagebox as msg
import pickle
import admin_menu 
from signup import signin
from ui import ui 
import csv
import admin_helper
from random import randint
from tickt_display import searching
from mainwindow import mainwindow as func
from search import search as s
from search import cancel as c

def signup():
    global signf
    signf=Tk()
    signf.geometry('1920x1080')
    signf.title('LOGIN')
    Label(signf,text='USERNAME',font='none 37 bold').pack()
    Username1=Entry(signf)
    Username1.pack()
    Label(signf,text='PASSWORD',font='none 37 bold').pack()
    pass11=Entry(signf)
    pass11.pack()
    def confirm():
        check=False
        global x,y
        x=pass11.get()
        y=Username1.get()
        if [y,x]==['Adminopt','Adminopt123']:
            check=True
            signf.destroy()
            admin_menu.adminmenu1()
        with open(r'database\registeredcs.csv','r')as f :
            reader=csv.reader(f)
            for i in reader:
                if [y,x]==i:
                    check=True
                    signf.destroy()
                    ui()
                    break
            if not check:
                msg.showwarning('showwarning','ENTER CORRECT USRNAME AND PASSWORD!!')
        
    Conf=Button(signf,text='CONFIRM',command=confirm)
    Conf.pack()
    Login=Button(signf,text='REGISTER',command=signin).pack()
    signf.mainloop()
