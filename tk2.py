from tkinter import *
from datetime import date

#create window
root = Tk()
root.title("getting started with widgets")
root.geometry("400x400")

#add widget
#add labul
lbl = Label(root, text="hey there!", fg ="white" , bg ="#072F5F" , height=1, width = 300)

#add label fo rname as input from user
#use entry widget to create a tect box for user to enter detai
name_lbl = Label(text="Name : " , bg="#4895D3")
name_entry = Entry()

#fucntion to display a message
def display():
    #rea input
    name = name_entry.get()
    #declaring a global variable
    global msg
    msg = "welcome to the application bro \n today date is: "
    greet = "Hello "+name+"\n"

    #deisplay details in a text bpx
    #specify where to add the details inside the text box
    text_box.insert(END, greet)
    text_box.insert(END, msg)
    text_box.insert(END, date.today())

#add a text widget to display information.messages
text_box = Text(height=3)

#add butoon and give value of cmd as anme of the fucn tion
#press button, display fucntion will be called automaticallty
btn = Button(text="Begin", command=display, height = 1, bg="#1261A0", fg='white')

#organize all widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

#MOST CRITICAL
root.mainloop()


