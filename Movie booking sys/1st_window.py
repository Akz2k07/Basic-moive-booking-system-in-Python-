from PIL import Image,ImageTk,ImageGrab
from tkinter import*
from signin import signup
import admin_menu
from ui import ui
import csv
from tkinter import messagebox as msg
from book_test import movieselection as ms
window=Tk()
def testing():
    window.destroy()
    signup()
window.title('PRESS ON THE SCREEN')
window.geometry('1920x1080')
Image=PhotoImage(master=window,file=r"images/CINEMAGO.png")
Button(window,text='',command=testing,image=Image).pack(expand=True,fill='both')
window.mainloop()