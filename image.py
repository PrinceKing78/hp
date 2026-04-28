from tkinter import *
from PIL import Image, ImageTk
root = Tk()
img = Image.open("image.py")
img = ImageTk.PhotoImage(image)
label = Label(root, image=img)
label.pack()
root.mainloop()
