import tkinter as tk
from pydoc import text


class Stats:
    def __init__(self, parent):
        self.root = tk.Toplevel(parent)
        self.root.title("Stats")
        self.root.geometry("600x600")
        self.overlay_image = tk.PhotoImage(file="Images/Menu_overlay.png")
        self.overlay_label = tk.Label(self.root, image=self.overlay_image)
        self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
        self.root.bind('<Configure>', self.on_resize)
        tk.Label(
            self.root,
            text="PLAY SAPER",
            font=("Times New Roman", 20),
        ).pack(pady=10)
        tk.Text(
            self.root,
            font=("Times New Roman", 20),
            wrap="word"
        )
        self.my_text.insert("end","dziala to")
    def on_resize(self, event):
        if event.widget == self.root:
            self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")



