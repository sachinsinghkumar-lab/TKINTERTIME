import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title('restaurant management app')
        
        self.menu_items = {
            "FRIES": 2,
            "SPICY FIRES": 3,
            "BURGER":3,
            "TRIPLE T BURGER": 4,
            "PIZZA": 3,
            "DRINKS":1
        }

        self.exchange_rate = 92
        
        self.setup_background(root)

        frame = ttk.Frame(root)
        frame.place(relx = 0.5, rely = 0.5, anchpr=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant order management"
            font = ("Arial", 20, "bold")
        
        ).grid(row=0, columnspan=3, padx=10, pady=10)

        self.meny_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items(), start = 1):
            label = ttk.Label(
                frame,
                text=f"{item} (${price}):",
                font=("Arial", 12)

            )
            label.grid(row=1, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        self.currency_var = tk.StringVar()
        ttk.Label(
            frame,
            text="select currency:",
            font=("Arial", 12)

        ).grid(row=len(self.menu_items) + 1, column=0, padx=10, pady=5)

        #dropdown for currency selection
        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            values=["USD", "EUR", "GBP"],
            state="readonly"
        )
        currency_dropdown.grid(row=len(self.menu_items) + 1, column=1, padx=10, pady=5)

        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_menu_prices)

        order_button = ttk.Button(
            frame, 
            text="place order"
            command = self.place_order
        )
        order_button.grid(
            row = len(self.menu_items)+2
            columnspan = 3,
            padx = 10,
            pady=10
        )

    #method to set up the background img.jpg
    def setup_bacground(self,root):
        bg_width, bg_height = 800,600
        cavas = tk.Canvas (root, width=bg_width, heigh=bg_height)
        canvas.pack()

        img - Image.open("img.jpg")
        img = img.resize((bg_width, bg_height), Image.Resampling.LANCZOS)

        background_image = ImageTk.PhotoImage(img)

        cavas.create_image(0, 0, anchor=tk.NW, image=background_image)
        