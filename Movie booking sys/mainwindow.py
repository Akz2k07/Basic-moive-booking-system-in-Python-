from tkinter import *
import csv
from book_test import movieselection as ms
def mainwindow():
    L1=[]
    def main2(selectedvalue):
        window2=Tk()
        window.title('CINEMAGO BOOKING')
        def destroying():
            window2.destroy()
        window2.geometry('1920x1080')
        window2.resizable(True,True)
        window2['bg']='black'
        L2=[]
        with open(r"database\adminworkmain.csv") as f:
            reader=csv.reader(f)
            for i in reader:
                if i[0]==selectedvalue:
                    L2+=[i[1]]
        selected_thtr=StringVar(window2)
        selected_time=StringVar(window2)
        selected_thtr.set('Select the theatre')
        selected_time.set('Select a time')
        time=['Morning','Evening','Night']
        menu1=OptionMenu(window2,selected_thtr,*L2)
        menu1.place(x=500,y=250)
        menu1.config(bg='black',fg='cyan',width=40,font='none 15')
        menu2=OptionMenu(window2,selected_time,*time)
        menu2.config(bg='black',fg='cyan',width=40,font='none 15')
        menu2.place(x=500,y=300)
        Button(window2,text='SELECT TICKET',font='none 10',bg='black',fg='cyan',width=14,command=lambda:[destroying(),ms(selectedvalue,selected_thtr.get(),selected_time.get())]).place(x=650,y=350)
        window.destroy()
    def  main1():
        global window
        window=Tk()
        window.title('CINEMAGO BOOKING')
        window.geometry('1920x1080')
        window.resizable(True,True)
        window['bg']='black'
        L1=[]
        L2=[]
        with open(r"database\adminworkmain.csv") as f:
            reader=csv.reader(f)
            for i in reader:
                L1+=[i[0]]
                L2+=[i[1]]
        selected_value=StringVar(window)
        selected_value.set('Select the Movie Name')
        menu=OptionMenu(window,selected_value,*L1)
        menu.config(bg='black',fg='cyan',width=40,font='none 15')
        menu.place(x=500,y=300)
        Button(window,text='CONTINUE',width=10,font='none 10',command=lambda: main2(selected_value.get()),bg='black',fg='cyan').place(x=700,y=350)
        window.mainloop()
    main1()