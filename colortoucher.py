import tkinter as tk
from tkinter.colorchooser import askcolor

current_color = "#FF5733" 
tool_mode = "rectange"

start_x = None
start_y = None
current_drawn_shape = None

def choose_color():
    global current_color
    color_info = askcolor()
    color_hex = color_info[1]
    if color_hex:
        current_color = color_hex
        color_label.config(text=f"color:{color_hex}", bg=color_hex)

def set_tool(mode):
    global tool_mode
    tool_mode = mode
    if mode == "rectange":
        status_label.config(text="Tool: Rectangle")
    elif mode == "oval":
        status_label.config(text="Tool: Oval")
    elif mode == "line":
        status_label.config(text="Tool: Line")
    elif mode == "eraser":
        status_label.config(text="Tool: Eraser")
    elif mode == "clear":
        my_canvas.delete("all")
        status_label.config(text="Canvas cleared")
    elif mode == "fill":
        status_label.config(text="Tool: Fill")

    

#mouse interaction handling
 
def on_canvas_press(Event):
    global start_x, start_y, current_drawn_shape, tool_mode, current_color

    if tool_mode == "fill":
        clicked_item = my_canvas.find_withtag("current")
        if clicked_item:
            my_canvas.itemconfig(clicked_item, fill=current_color)


    #if in the draewing mode record mouse start position
    elif tool_mode in ["rectange", "oval", "line"]:
        start_x = Event.x
        start_y = Event.y

        #start drawing placeholder shae sixe 0
        if tool_mode == "rectange":
            current_drawn_shape = my_canvas.create_rectangle(start_x, start_y, start_x, start_y, outline=current_color)
        elif tool_mode == "oval":
            current_drawn_shape = my_canvas.create_oval(start_x, start_y, start_x, start_y, outline=current_color)
        elif tool_mode == "line":
            current_drawn_shape = my_canvas.create_line(start_x, start_y, start_x, start_y, fill=current_color)

def on_canvas_drag(Event):
    global start_x, start_y, current_drawn_shape, tool_mode

    #update the shape dimensions dynamically as the user drag mouse
    if tool_mode in ["rectange", "oval", "line"] and current_drawn_shape:
        if tool_mode == "rectange":
            my_canvas.coords(current_drawn_shape, start_x, start_y, Event.x, Event.y)
        elif tool_mode == "oval":
            my_canvas.coords(current_drawn_shape, start_x, start_y, Event.x, Event.y)
        elif tool_mode == "line":
            my_canvas.coords(current_drawn_shape, start_x, start_y, Event.x, Event.y)

def on_canvas_drag(event):
    global start_x, start_y, current_drawn_shape, tool_mode

    #update the shape dimensions dynamically as the user drag mouse
    if tool_mode in ["rectange", "oval", "line"] and current_drawn_shape:
        if tool_mode == "rectange":
            my_canvas.coords(current_drawn_shape, start_x, start_y, event.x, event.y)
        elif tool_mode == "oval":
            my_canvas.coords(current_drawn_shape, start_x, start_y, event.x, event.y)
        elif tool_mode == "line":
            my_canvas.coords(current_drawn_shape, start_x, start_y, event.x, event.y)

def on_canvas_release(event):
    global start_x, start_y, current_drawn_shape, tool_mode

    #reset the drawing state
    if tool_mode in ["rectange", "oval", "line"]:
        start_x = None
        start_y = None
        current_drawn_shape = None



parent = tk.Tk()
parent.title("mini vector paint progam")
parent.geometry("800x600")

#color status header
color_label = tk.Label(parent, text=f"color:{current_color}", bg=current_color, fg="white", font=("Arial", 12))
color_label.pack(fill="x")

#tolbar frame
toolbar = tk.Frame(parent, bg="lightgray")
toolbar.pack(side="top", fill="x")

#butons
btn_color = tk.Button(toolbar, text="Choose Color", command=choose_color)
btn_color.pack(side="left", padx=5, pady=5)

btn_rect = tk.Button(toolbar, text="Rectangle", command=lambda: set_tool("rectange"))
btn_rect.pack(side="left", padx=5, pady=5)

btn_oval = tk.Button(toolbar, text="Oval", command=lambda: set_tool("oval"))
btn_oval.pack(side="left", padx=5, pady=5)

btn_line = tk.Button(toolbar, text="Line", command=lambda: set_tool("line"))
btn_line.pack(side="left", padx=5, pady=5)

btn_eraser = tk.Button(toolbar, text="Eraser", command=lambda: set_tool("eraser"))
btn_eraser.pack(side="left", padx=5, pady=5)

btn_clear = tk.Button(toolbar, text="Clear Canvas", command=lambda: set_tool("clear"))
btn_clear.pack(side="left", padx=5, pady=5)

btn_fill = tk.Button(toolbar, text="Fill", command=lambda: set_tool("fill"))
btn_fill.pack(side="left", padx=5, pady=5)
global my_canvas
my_canvas = tk.Canvas(parent, bg="white", width=800, height=500)    
my_canvas.pack(fill="both", expand=True)
#canvas layout
my_canvas.bind("<Button-1>", on_canvas_press)
my_canvas.bind("<B1-Motion>", on_canvas_drag)
my_canvas.bind("<ButtonRelease-1>", on_canvas_release)

#footer status bar
status_label = tk.Label(parent, text="Tool: Rectangle", bg="lightgray", font=("Arial", 12))
status_label.pack(side="bottom", fill="x")

parent.mainloop()

