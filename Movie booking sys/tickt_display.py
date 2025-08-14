from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk,ImageGrab 
import csv
def searching(value):
    count=0
    seat=''
    id=name=seat=thrt=time=''
    try:
        with open(r'database\adminworkmain2.csv','r') as f:
            reader=csv.reader(f)
            for i in reader:
                if i[3]==value:
                    id=i[3]
                    name=i[0]
                    seat+=i[2]+','
                    thrt=i[1]
                    time=i[4]
                    count+=1
    except:
        pass
    def prin():
        global w5,st
        w5=Tk()
        Label(w5,text='enter filename to be save').pack()
        st=Entry(w5)
        st.pack()
        Button(w5,text='done!',command=pri).pack()

    def pri():
        fnm=st.get()
        w5.destroy()
        grabcanvas=ImageGrab.grab(bbox=None)
        grabcanvas.save("tickets/"+str(fnm)+'.jpg')
    if count==0:
        messagebox.showerror('Error','Enter a valid booking id')
    else:
        window=Tk()
        window.title('TICKET CENTER')
        window.geometry('1920x1080')
        Image=PhotoImage(master=window,file=r"images\movie_ticket2.png")
        x=Label(window,image=Image)
        x.pack()
        Label(window,text='BOOKING ID:'+id+'(DO NOT SHARE)',font='none 15 bold',bg='white').place(x=625,y=100)
        Label(window,text='MOVIE:'+name,font='none 15 bold',bg='white').place(x=625,y=125)
        Label(window,text='SEAT NUMBERS:'+seat,font='none 15 bold',bg='white').place(x=625,y=150)
        Label(window,text='THEATRE:'+thrt,font='none 15 bold',bg='white').place(x=625,y=175)
        Label(window,text='SESSION:'+time,font='none 15 bold',bg='white').place(x=625,y=200)
        Button(window,text='Print',command=prin,width=20).place(x=700,y=400)
        Button(window,text='EXIT TO MAIN MENU',width=20,command=lambda:window.destroy()).place(x=700,y=450)
        window.mainloop()
