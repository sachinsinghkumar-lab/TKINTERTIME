import tkinter as tk 

root = tk.Tk()
root.title("example of pack method")
root.geometry("400x400")
label1 = tk.Label(root, text="Name : ")
label1.pack(pady=5)

entry1 = tk.Entry(root)
entry1.pack(pady=5, padx=20)

label2 = tk.Label(root, text="Age : ")
label2.pack(pady=5)

entry2 = tk.Entry(root)
entry2.pack(pady=5, padx=20)

result = tk.Label(root, text="")
result.pack(pady=10)

def show_info():
    name = entry1.get()
    age = entry2.get()
    result.config(text=f"helo {name}, u are {age} yrs old")

button = tk.Button(root, text="Submit", command=show_info)
button.pack(pady=10)

root.mainloop()

