import tkinter
import random
import pyperclip
import os
from tkinter import messagebox
from tkinter import *
from dotenv import load_dotenv
load_dotenv()
default_mail_id = os.getenv("Enter_your_Default_mail_id")
#--------------------Password Generator--------------------#
def generate_password():
    password_list = []
    lower_case_letters = []
    upper_case_letters = []
    symbols = ['!','@','#','$','%','^','&','*','-','+']
    numbers=['1','2','3','4','5','6','7','8','9','0']
    for i in range(97,123):
        lower_case_letters.append(chr(i))
    for i in range(65,91):
        upper_case_letters.append(chr(i))
    complete_string = lower_case_letters + upper_case_letters + symbols + numbers
    shuffled_letters = random.sample(complete_string,len(complete_string))
    password_len=random.randint(8,20)
    for i in range(password_len):
        l=random.choice(shuffled_letters)
        password_list.append(l)
    computer_password="".join(password_list)
    password_entry.insert(0,computer_password)
    pyperclip.copy(computer_password)
#------------------------Save file---------------------------#
def save():
    website=website_entry.get()
    mail = mail_entry.get()
    phone = phone_number_entry.get()
    user_password = password_entry.get()
    if len(website)==0 or len(mail)==0 or len(phone) ==0 or len(user_password)==0:
        messagebox.showinfo(message="Please don't leave the fields empty")
    else:
        data_file= open("data.txt","a")
        data_file.write(f"{website} | {mail}| {phone}| {user_password}\n")
        data_file.close()
        website_entry.delete(0,END)
        phone_number_entry.delete(0,END)
        password_entry.delete(0,END)

#---------------------------User Interface-------------------#
window = tkinter.Tk()
window.title("Password Generator")
canvas=tkinter.Canvas(height=400,width=400)
window.config(padx=20,pady=20)
lock_img = tkinter.PhotoImage(file="logo.png")
canvas.create_image(200,200,image=lock_img)
canvas.grid(row=0,column=1)
#----------------------Label--------------------#
website_label = tkinter.Label(text="Website:")
website_label.grid(row=1,column=0)
mail_label = tkinter.Label(text="E-mail:")
mail_label.grid(row=2,column=0)
phone_number_label =tkinter.Label(text="Phone Number :")
phone_number_label.grid(row=3,column=0)
password_label = tkinter.Label(text="Password")
password_label.grid(row=4,column=0)
#--------------------Entry--------------------#
website_entry =tkinter.Entry(width=36)
website_entry.focus()
website_entry.grid(row=1,column=1,columnspan=2)
mail_entry=tkinter.Entry(width=36)
mail_entry.insert(0,default_mail_id)
mail_entry.grid(row=2,column=1,columnspan=2)
phone_number_entry = tkinter.Entry(width=36)
phone_number_entry.grid(row=3,column=1,columnspan=2)
password_entry = tkinter.Entry(width=20)
password_entry.grid(row=4,column=1)
#--------------------button-----------------------------#
password_button = tkinter.Button(text="Generate Password",width=20,command=generate_password)
password_button.grid(row=4,column=2,columnspan=2)
add_button = tkinter.Button(text="Add",width=20,command=save)
add_button.grid(row=5,column=1,columnspan=2)


window.mainloop()