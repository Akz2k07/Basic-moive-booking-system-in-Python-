from tkinter import*
from tkinter import messagebox
import csv
from admin_helper import signup

def adminmenu1():
    global entry1,entry2,entry3,entry4,window
    window=Tk()
    window.title('ADMIN MENU(CONFIDENTIAL)')
    window.geometry('1920x1080')
    Label(window,text='ADMIN MENU',font='none 25 bold').place(x=650,y=10)
    nm=Label(window,text='Enter movie name',font='none 18').place(x=10,y=110)
    entry1=Entry(window)
    entry1.place(x=230,y=120)
    theatre=Label(window,text='Enter theatre name',font='none 18').place(x=10,y=190)
    entry2=Entry(window)
    entry2.place(x=230,y=200)
    Movie_Id=Label(window,text='Enter Movie Id',font='none 18').place(x=10,y=280)
    entry3=Entry(window)
    entry3.place(x=230,y=285)
    Button(window,text='ADD DETAILS',command=adddetails).place(x=10,y=350)
    rmMovie_Id=Label(window,text='Enter Movie Id to be removed',font='none 18').place(x=700,y=110)
    entry4=Entry(window)
    entry4.place(x=1025,y=115)
    Button(window,text='REMOVE DETAILS',command=removedetails).place(x=700,y=150)
    Button(window,text='MODIFY EXISTING DETAILS BY MOVIE ID',command=admin_menu2).place(x=500,y=500)
    Button(window,text='EXIT ADMIN MENU',font='none 16',command=lambda:movingon2()).place(x=10,y=500)
    window.mainloop()

def admin_menu2():
        global entry5,entry6,entry7,window2
        window.destroy()
        window2=Tk()
        window2.title('ADMIN MENU(CONFIDENTIAL)')
        window2.geometry('1920x1080')
        Label(window2,text='ADMIN MENU',font='none 25 bold').place(x=650,y=10)
        theatre_new=Label(window2,text='Enter new theatre name',font='none 18').place(x=10,y=280)
        entry7=Entry(window2)
        entry7.place(x=280,y=285)
        org_ID=Label(window2,text='Enter org Movie ID',font='none 18').place(x=10,y=110)
        entry5=Entry(window2)
        entry5.place(x=280,y=120)
        name_new=Label(window2,text='Enter new movie name',font='none 18').place(x=10,y=190)
        entry6=Entry(window2)
        entry6.place(x=280,y=200)
        Button(window2,text='Modify',font='none 16',command=modifydetails).place(x=10,y=350)
        Button(window2,text='EXIT',font='none 16',command=lambda:movingon()).place(x=10,y=500)
        Button(window2,text='BACK',font='none 16',command=lambda:movingon3()).place(x=700,y=500)
        window2.mainloop()
# functions

def adddetails():
    name=entry1.get()
    theatre=entry2.get()
    id=entry3.get()
    checker=False
    with open(r'database/adminworkmain.csv','r') as f:
        reader=csv.reader(f)
        for row in reader:
            
            if row[2]==id:
                checker=True
    if not checker:
        with open(r'database/adminworkmain.csv','a',newline='') as f:
             writer=csv.writer(f)
             writer.writerow([name,theatre,id])
        messagebox.showinfo(title='ADMIN',message='ADDITION SUCCESSFUL')
        
    else:
        messagebox.showwarning(parent=window,title='ADMIN NOTCE',message='PLEASE ENTER AN UNUSED MOVIE ID')
    
def removedetails():
    check=False
    id=entry4.get()
    records=[]
    with open(r'database/adminworkmain.csv','r') as f:
        reader=csv.reader(f)
        for row in reader:
            if row[2]!=id:
                records.append(row)
            else:
                check=True
    with open(r'database/adminworkmain.csv','w',newline='') as f:
        writer=csv.writer(f)
        for row in records:
            writer.writerow(row)
    if not check:
        messagebox.showinfo(parent=window,title='ADMIN',message='ENTER A VALID MOVIE ID')
    else:
        messagebox.showinfo(parent=window,title='ADMIN',message='REMOVAL SUCCESSFUL')
    
def modifydetails():
    id=entry5.get()
    name=entry6.get()
    theatre=entry7.get()
    records=[]
    with open(r'database/adminworkmain.csv','r') as f:
        check=False
        reader=csv.reader(f)
        for row in reader:
            if row[2]!=id:
                records.append(row)
            else:
                check=True
                records.append([name,theatre,id])
    with open(r'database/adminworkmain.csv','w',newline='') as f:
        write=csv.writer(f)
        for i in records:
            write.writerow(i)
    if not check:
        messagebox.showwarning(parent=window2,title='ADMIN',message='PLEASE ENTER A VALID MOVIE ID')
    else:
        messagebox.showinfo(parent=window2,title='ADMIN',message='MODIFICATION SUCCESSFUL')

def movingon():
    window2.destroy()
    signup()
def movingon2():
    window.destroy()
    signup()
def movingon3():
    window2.destroy()
    adminmenu1()





