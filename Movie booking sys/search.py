from tkinter import*
from tkinter import messagebox
import csv
from tickt_display import searching

def search():
    def submit():
        value=entr.get()
        window.destroy()
        searching(value)
    window=Tk()
    window.title('CINEMAGO SEARCH')
    window.geometry('1920x1080')
    window.config(bg='black')
    lab=Label(window,text='Enter your booking id',bg='black',fg='cyan',width=25,font='none 25 bold').place(x=500,y=200)
    entr=Entry(window,bg='black',fg='cyan',width=23,font='none 20 bold')
    entr.place(x=575,y=250)
    
    but=Button(window,text='Confirm',bg='black',fg='cyan',width=20,font='none 20 bold',command=submit)
    but.place(x=575,y=300)
    window.mainloop()

def cancel():
    count=0
    window2=Tk()
    window2.title('CINEMAGO CANCELLATION')
    def destroying():
        window2.destroy()
    window2.geometry('1920x1080')
    window2.config(bg='black')
    lab=Label(window2,text='Enter your booking id',bg='black',fg='cyan',width=25,font='none 25 bold').place(x=500,y=200)
    entr=Entry(window2,bg='black',fg='cyan',width=23,font='none 20 bold')
    entr.place(x=575,y=250)
    def cancel_show():
        flag=False
        value=entr.get()
        row=[]
        with open(r'database\adminworkmain2.csv','r') as f:
            reader=csv.reader(f)
            for i in reader:
                if i[3]!=value:
                     row.append(i)
                else:
                    flag=True
        with open(r'database\adminworkmain2.csv','w',newline='') as f:
            writer=csv.writer(f)
            for i in row:
                writer.writerow(i)
        window2.destroy()
        if not flag:
            messagebox.showwarning(title='Ticket Cancellation',message='Please enter a valid booking id')
        else:
            messagebox.showinfo(title='Ticket Cancellation',message='Ticket Successfully cancelled')
    but=Button(window2,text='Confirm',bg='black',fg='cyan',width=20,font='none 20 bold',command=cancel_show).place(x=575,y=300)
    window2.mainloop()



