
import random
from tkinter import Tk, Label , Entry ,Button,Radiobutton,StringVar,Checkbutton
window =Tk()
window.title("Password Generator")


website_label = Label(window,text="Website")
website_label.grid(row=0, column=0,pady=10,padx=10,sticky="e")

website_entry = Entry(window,width=50)
website_entry.grid(row=0 , column=1, columnspan=3,pady=10,padx=(0,10),sticky="w")

username_label = Label(window, text="Username")
username_label.grid(row=1 , column=0,pady=(0,10),padx=10,sticky="e")

username_entry = Entry(window, width=50)
username_entry.grid(row=1 , column=1 , columnspan=3,pady=(0,10),padx=(0,10),sticky="w")

password_label= Label(window,text="Password")
password_label.grid(row=6,column=0,pady=(0,10),padx=10,sticky="e")

password_entry= Entry(window, width=20,state="readonly")
password_entry.grid(row=6,column=1,pady=(0,10),padx=(0,10),sticky="w")

def password_generator_button_clicked():
    website=website_entry.get()
    username = username_entry.get()

    website_username = website+username

    website_username_list=[]

    password_level = level.get()
    if password_level == "medium":
        for char in website_username:
            website_username_list.append(char)

        random.shuffle(website_username_list)

        password = ""
        for char in website_username_list[:10]:
            password+=char

        password_entry.config(state="normal")
        password_entry.delete(0,"end")
        password_entry.insert(0,password)
        password_entry.config(state="readonly")

    elif password_level=="easy":
        for char in website_username:
            website_username_list.append(char)

        
        random.shuffle(website_username_list)
        password = ""
        for char in website_username_list[:8]:
                    password+=char
        password_entry.config(state = "normal")
        password_entry.delete(0,"end")
        password_entry.insert(0,password)
        password_entry.config(state="readonly")

    elif password_level == "hard":
        for char in website_username:
              website_username_list.append(char)
        
        random.shuffle(website_username_list)
        password =""
        for char in website_username_list[:12]:
             password+=char
        password_entry.config(state="normal")
        password_entry.delete(0,"end")
        password_entry.insert(0,password)
        password_entry.config(state="readonly")
             
    



level=StringVar(value ="medium")

easy =Radiobutton(window,
                      text ="Easy(8char)",
                      variable = level,
                      value = "easy")

medium =Radiobutton(window,
                        text = "Medium(10char)",
                        variable = level,
                        value = "medium")

hard =Radiobutton(window,
                      text = "Hard(12char)",
                      variable = level,
                      value = "hard")

easy.grid(row = 3, column = 1,pady =(0,10),padx=10)
medium.grid(row = 3 , column = 2 ,pady=(0,10),padx=(0,10))
hard.grid(row =3,column = 3  ,pady=(0,10), padx = (0,10))






password_generator_button = Button(window,text="Generate",command=password_generator_button_clicked) #bind event click
password_generator_button.grid(row=6, column=3,pady=(0,10),padx=(0,10),sticky="e")






window.mainloop()
