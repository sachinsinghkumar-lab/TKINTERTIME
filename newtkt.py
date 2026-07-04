from tkinter import *

root = Tk()
root.title('LOGIN APP')
root.geometry('400x400')

#crate a frame to organize elements better
frame = Frame(master=root, height=200, width=360, bg="#d0efff")

#add widgets
#add labeo
lbl1 = Label(master=frame, text="Username", bg="#d0efff", fg="black")
lbl2 = Label(master=frame, text="Password", bg="#d0efff", fg="black")
lbl3 = Label(master=frame, text="Login", bg="#d0efff", fg="black")

#use entry wiudget to create a test box for user to enter detrtailsss
name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show="*")

#function to display a message
def display():
    name = name_entry.get()
    greet = "Hey"  + name + "!"
    message = "\ncongratulaitiosn for new acc!!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

#textbox to doisplay a msg
textbox = Text(fg="black", height=3)

#add button when rpessed mesage willm be displayed
btn = Button(text="create account", command=display)


#arrange all the widgets usign .place
frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=88)
email_entry.place(x=150, y=88)
lbl3.place(x=20, y=140)
pass_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)


root.mainloop()
