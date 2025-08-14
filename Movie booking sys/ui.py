from tkinter import*
import pickle
from mainwindow import mainwindow as func
from search import search as s
from search import cancel as c
import admin_helper
def ui():
    window=Tk()
    window.title('WELCOME TO CIEMAGO')
    def exiting():
        window.destroy()
        admin_helper.signup()
    window.geometry('10000x10000')
    window.configure(bg='Black')
    window.title('Ui')
    Button(window,text='BOOK',bg='black',width=7,font='none 25 bold',fg='cyan',command=func).place(x=650,y=200)
    Button(window,text='CANCEL',bg='black',width=7,font='none 25 bold',fg='cyan',command=c).place(x=650,y=300)
    Button(window,text='STATUS',bg='black',width=7,font='none 25 bold',fg='cyan',command=s).place(x=650,y=400)
    Button(window,text='EXIT',bg='black',width=7,font='none 25 bold',fg='cyan',command=exiting).place(x=650,y=500)
    window.mainloop()
