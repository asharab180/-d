from tkinter import *
from tkinter import messagebox
from PTL import Image, ImageTk

# Setting up Main Window
root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x800')

# Adding Image and Labels in the Main Window
upload = Image.open("app_img.jpg")

# Resize the image using resize() method
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg='light blue')
label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg='light blue'
)
label1.place(relx=0.5, y=340, anchor=CENTER)


# Function to display a messagebox and proceed if OK is clicked
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )
    if MsgBox == 'ok':
        topwin()


# Function for opening new/top window
def topwin():
    top = Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg='light grey')
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter total amount", bg='light grey')
    label.place(x=20, y=20)

    entry = Entry(top)
    entry.place(x=150, y=20)

    lbl = Label(top, text="Here are number of notes for each denomination", bg='light grey')
    lbl.place(x=20, y=70)

    # Labels for denominations
    l1 = Label(top, text="2000", bg='light grey')
    l2 = Label(top, text="500", bg='light grey')
    l3 = Label(top, text="100", bg='light grey')

    l1.place(x=20, y=120)
    l2.place(x=20, y=160)
    l3.place(x=20, y=200)

    # Entry boxes for results
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    t1.place(x=100, y=120)
    t2.place(x=100, y=160)
    t3.place(x=100, y=200)

    # Calculator function
    def calculator():
        try:
            amount = int(entry.get())

            n2000 = amount // 2000
            amount = amount % 2000

            n500 = amount // 500
            amount = amount % 500

            n100 = amount // 100
            amount = amount % 100

            # Insert results
            t1.delete(0, END)
            t1.insert(0, n2000)

            t2.delete(0, END)
            t2.insert(0, n500)

            t3.delete(0, END)
            t3.insert(0, n100)

        except:
            messagebox.showerror("Error", "Please enter a valid number")

    # Button to calculate
    btn = Button(top, text="Calculate", bg="white", command=calculator)
    btn.place(x=250, y=120)


# Adding Buttons to the main window
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="white",
    padx=15,
    pady=5
)
button1.place(relx=0.5, y=400, anchor=CENTER)

root.mainloop()




