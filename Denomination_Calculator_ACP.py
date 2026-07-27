from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Password Strength Checker App")
window.geometry("400x285")

def password_strength_checker():
    p = entry_2.get()
    p_length = len(p)

    if p_length <= 0:
        messagebox.showerror("Error", "Please enter a vaild password.")

    elif p_length <= 5:
        result_label.config(text = "Password Strength: Weak", fg = "#FF0000")
   
    elif p_length >= 6 and p_length <= 8:
        result_label.config(text = "Password Strength: Medium", fg = "#CED504")
   
    elif p_length >= 8 and p_length <= 12:
        result_label.config(text = "Password Strength: Strong", fg = "#23F10D")
         
    elif p_length > 12:
        result_label.config(text = "Password Strength: Very Strong", fg = "#057F0D")

frame = Frame(master = window, height = 200, width = 360, bg = "#D0EFFF")

label_1 = Label(frame, text = "Name", bg = "#3895D3", fg = "#FFFFFF", width = 12)
label_2 = Label(frame, text = "Password", bg = "#3895D3", fg = "#FFFFFF", width = 12)

entry_1 = Entry(frame)
entry_2 = Entry(frame, show = "*")

button = Button(text = "Check", command = password_strength_checker, bg = "#3903FC")

frame.place(x = 20, y = 0)
label_1.place(x =  20, y = 20)
entry_1.place(x = 150, y = 20)
label_2.place(x = 20, y = 80)
entry_2.place(x = 150, y = 80)
button.place(x = 130, y = 150)
result_label = Label(text = "")
result_label.place(x = 20, y = 200)

window.mainloop()