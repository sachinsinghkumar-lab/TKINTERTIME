from tkinter import *

window = Tk()
window.title("Event Handler")
window.geometry("400x300")

#event handle for keypres
def handle_keypress(event):
    """print the chara associated to the key pressed"""
    print(event.char)

#nomd keyupressded evem to hande_keypre
window.bind("<Key>", handle_keypress)
#buotn
def handle_button_click(event):
    """print a message when the button is clicked"""
    print("Button was LEFT CLICK")


def handle_click2(event):
    """print a message when the button is clicked"""
    print("Button was RIGHT CLICK")


button = Button(text="click me")
button.pack()

button.bind("<Button-1>", handle_button_click)
button.bind("<Button-3>", handle_click2)


window.mainloop()