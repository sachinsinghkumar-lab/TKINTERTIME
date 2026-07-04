from tkinter import *

#create window
root = Tk()
root.title('NUmer pad')
root.geometry('250x300')

#create frame to organize elemtns better
#frame = Frame(master=root, height = 200, width = 360, bg="#d0efff")

nums = [[9,8,7],[6,5,4],[3,2,1],['#', 0, '*']]

for i in range(4):
    root.columnconfigure(i, weight=1, minsize=75)
    root.rowconfigure(i, weight=2, minsize=50)
    for j in range(0, 3):
        frame = Frame(
            master = root,
            relief = FLAT, 
            borderwidth=20
        )
        frame.grid(row=i, column=j)
        label = Label(master=frame, text=nums[i][j], bg="#d0efff", fg="black")
        label.pack(padx=3, pady=3)

root.mainloop()