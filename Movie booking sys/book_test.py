from tkinter import *
from tkinter import messagebox
import csv
from random import randint
from tickt_display import searching
selected_seats = set()
def movieselection(movie_name, theatre, time):
    bookingid=0
    booked_seats = set()
    with open(r'database/adminworkmain.csv', 'r') as f:
        reader = csv.reader(f)
        movies_theatres = [(row[0], row[1]) for row in reader]

   # if (movie_name, theatre) not in movies_theatres:
        #messagebox.showerror("Error", "Movie or theatre not found.")
    with open(r'database/adminworkmain2.csv', 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            try:
                if row[0] == movie_name and row[1] == theatre:
                    booked_seats.add(row[2])
            except:
                pass
    def toggle_seat(row, col):
        seat_id = f"{row}-{col}"
        if seat_id in selected_seats:
            selected_seats.remove(seat_id)
            seats[row][col].config(bg="white")
        else:
            selected_seats.add(seat_id)
            seats[row][col].config(bg="green")

    def book_seats():
        if len(selected_seats) == 0:
            
            messagebox.showwarning("No Seats Selected", "Please select seats before booking.",master=self)
        else:
            booking_id=randint(10000,100000)
            with open(r'database/adminworkmain2.csv', 'a', newline='') as f:
                writer = csv.writer(f)
                global bookingid
                bookingid=randint(10000,100000)
                print(bookingid)
                for seat in selected_seats:
                    writer.writerow([movie_name, theatre, seat,bookingid,time])
            self.destroy()
            searching(str(bookingid))
            selected_seats.clear()

    self = Tk()
    self.title("Seat Selection System")
    self.geometry("1920x1080")

    Label(self, text=f"Select Seats for {movie_name} at {theatre} ({time})").pack()

    frame = Frame(self)
    frame.pack()

    rows, cols = 10, 10
    seats = []

    for r in range(rows):
        row = []
        for c in range(cols):
            seat_id = f"{r}-{c}"
            disabled=False
            if seat_id in booked_seats:
                color = "red"
                disabled=True
            else:
                color = "white" 
            btn = Button(frame, text=seat_id, width=5, bg=color, command=lambda r=r, c=c: toggle_seat(r, c))
            btn.grid(row=r, column=c)
            if(disabled):
                btn.config(state=DISABLED)
            row.append(btn)
        seats.append(row)
    Button(self, text="Book Seats", command=book_seats).pack()
    self.mainloop()
