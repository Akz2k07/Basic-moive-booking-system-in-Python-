from tkinter import *
from tkinter import messagebox as msg
import pickle
import csv
def signin():
    signw=Tk()
    signw.geometry('1920x1080')
    signw.title('SIGNUP MENU')
    Label(signw,text='USERNAME',font='none 37 bold').pack()
    Username=Entry(signw)
    Username.pack()
    Label(signw,text='PASSWORD',font='none 37 bold').pack()
    pass1=Entry(signw)
    pass1.pack()
    Label(signw,text='CONFIRM PASSWORD',font='none 37 bold').pack()
    pass2=Entry(signw)
    pass2.pack()
    def check():
        user=Username.get()
        passc=pass1.get()
        passb=pass2.get()
        check=False
        if passc==passb:
            with open(r'database\registeredcs.csv','r+',newline='') as f:
                reader=csv.reader(f)
                det=[i for i in reader]
                if [user,passc] not in det:
                    L=[Username.get(),pass1.get()]
                    writer=csv.writer(f)
                    writer.writerow(L)
                    signw.destroy()
                else:
                    msg.showinfo('PLESE NOTE','USERNAME ALREADY EXIST')
                 
        else:
            msg.showwarning('showwarning','ENTER SAME PASSWORD')
    bt=Button(signw,text='CONTINUE',command=check)
    bt.pack()
    signw.mainloop()




