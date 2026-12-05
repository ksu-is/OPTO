#gui from CALCGUI project
from tkinter import *
import os
import hashlib

def scan_photos(folder):
    photos = []
    for file in os.listdir(folder):
        if file.lower().endswith((".jpg", ".jpeg", ".png", ".heic")):
            photos.append(file)
    return photos

def hash_photo(path):
    with open(path, "rb") as photo:
        return hashlib.sha256(photo.read()).hexdigest()
class OPTO(Frame):
    def __init__(self, master):
        Frame.__init__(self, master)
        self.title = Label(self, text="OPTO -Photo Storage Optimizer")
        self.title.grid(row=0,column=0)
        self.entry = Entry(self, width=40)
        self.entry.grid(row=1, column=0)
        self.scan_bttn = Button(self, text="Scan Photos", width=20, height=3, command=lambda: self.scan())
        self.scan_bttn.grid(row=2, column=0)
        self.grid()
    def scan(self):
        folder = self.entry.get()
        if not os.path.isdir(folder):
            self.title.config(text="Folder not found.")
            return
        photos = scan_photos(folder)
        self.title.config(text=f"Total photos scanned: {len(photos)}")
    
root = Tk()
root.geometry("500x400")
root.title("OPTO")
app = OPTO(root)
root.mainloop()