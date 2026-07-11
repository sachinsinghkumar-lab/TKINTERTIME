from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry=("900x1080")

def msg():
    messagebox.showwarning("ALERT","ARE U SURE U WANT TO CONTINE?")
    #u can use .showerror() or .showinfo() also instead of .showwarning() to show different types of message boxes


#button
button = Button(root,text="CLICK ME FOR FREE MONEY",command=msg)
button.place(x=400,y=500)

#if presses OK when message.box warning comes, GUI effect displays like virus





root.mainloop()
