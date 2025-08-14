from tkinter import *




book=Tk()
book.title("Test place")
Booked=[[0,1],[0,2],[3,8],[7,7]]

for row in range(9):
    print(chr(ord("A")+row))
    for col in range(10):
        bt=Button(book,text=col+1)
        if([row,col] in Booked):
            bt.config(state="disabled")

        bt.pack()
book.mainloop()            
        
