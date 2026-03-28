import tkinter as tk

root = tk.Tk()
root.geometry("400x500")
root.title("Registration Form")
root.resizable(False,False)


def welcomes():
    Email =Email_in.get()
    name = name_in.get()
    pwd = Pass_in.get()
    phone = Phone_in.get()
    
    if pwd == "":
        welcome.config(text="Password is Needed", fg="red")
    
    elif Email == "":
        welcome.config(text="Email is Needed", fg="red")
    elif name =="":
        welcome.config(text="Name is Needed", fg="red")
    elif phone =="":
        welcome.config(text="Phone is Needed", fg="red")
    
        
    else:
        welcome.config(text=f'Welcome {name} !', fg="black")
        
        
    
title = tk.Label(root,text="Registration Form",fg = "blue",font=("Ariel",25,"bold"))
title.pack(pady=20)

fillin = tk.Frame(root,height=350)
fillin.pack(pady=10)

name = tk.Label(fillin,text="Name : ", font=("Ariel",14))
name.grid(row=0,column=0,pady=20)
name_in = tk.Entry(fillin,width=30)
name_in.grid(row=0,column=1)

Email = tk.Label(fillin,text="Email : ",font=("Ariel",14))
Email.grid(row=1,column=0,pady=20)
Email_in = tk.Entry(fillin,width=30)
Email_in.grid(row=1,column=1)


Phone = tk.Label(fillin,text="Phone : ",font=("Ariel",14))
Phone.grid(row=2,column=0,pady=20)
Phone_in = tk.Entry(fillin,width=30)
Phone_in.grid(row=2,column=1)

Pass = tk.Label(fillin,text="Password : ",font=("Ariel",14))
Pass.grid(row=3,column=0,pady=20)
Pass_in = tk.Entry(fillin,width=30)
Pass_in.grid(row=3,column=1)

button = tk.Button(root,text="Create Account",bg="blue", fg="white",width=20,height=1,font=("Ariel",15,"bold"),command=welcomes)
button.pack(pady=10)

welcome = tk.Label(text="",font=("Ariel",14))
welcome.pack(pady=5)
root.mainloop()
