#Full GUI expense tracker 


import tkinter as tk

bg_color = "#282A36"
frame_color = "#44475A"
text_color = "#F8F8F2"
accent_color = "#BD93F9"





root = tk.Tk()
root.title('GUI Expense Tracker')
root.geometry('450x450')
root.config(bg=bg_color)
root.rowconfigure(3, weight=1)  # let the listbox stretch
root.columnconfigure(0, weight=1)  # left spacer
root.columnconfigure(1, weight=2)  # content area
root.columnconfigure(2, weight=1)  # right spacer

def delete():
    terminate = display.curselection()
    if terminate:
        item_text = display.get(terminate[0])

        display.delete(terminate)
        try:
            price_str = item_text.split('$')[-1]
            price = float(price_str)
        except ValueError:
            price = 0.0
    global total 
    total = total - price
    total_var.set(f'Total: {total:.2f}')



#User input section, this is for name of expense, price


delete_button = tk.Button(root, text='Delete', command=delete, bg=bg_color, fg=text_color)
delete_button.grid(column=1, row=5, pady=5, sticky='ew')

 

#Name of expense

item_label = tk.Label(root, text='Enter Expense Name:', bg=bg_color, fg=text_color)
item_label.grid(column=0, row=0, sticky='ew', pady=6, padx=6)

user_item = tk.Entry(root, bg=bg_color, fg=text_color, insertbackground=text_color)
user_item.grid(column=1, row=0, sticky='ew', pady=6, padx=6)




#Price of expense

expense_label = tk.Label(root, bg=bg_color, fg=text_color, text='Enter Amount here:')
expense_label.grid(column=0, row=1, sticky='ew', pady=6, padx=6)

user_price = tk.Entry(root, bg=bg_color, fg=text_color, insertbackground=text_color)
user_price.grid(column=1, row=1, sticky='ew', pady=6, padx=6)


#total 
total = 0.0
total_var = tk.StringVar(value=f'Total: {total:.2f}')
total_lable = tk.Label(root, fg=text_color, bg=bg_color, textvariable=total_var)
total_lable.grid(column=1, row=6, pady=6, sticky='ew')




#Display area, this keeps track of the items and their prices 

display = tk.Listbox(root, bg=bg_color, fg=text_color, selectbackground=accent_color)
display.grid(row=3, column=1, sticky='nsew', padx=6, pady=6)

# Enter function

def enter():
    item = user_item.get()
    try:
        price = float(user_price.get())
    except ValueError:
        display.insert('end', f"⚠ Invalid amount for: {item}")
        root.after(3000, lambda: display.delete('end'))
        return
    

    global total 
    total += price
    total_var.set(f'Total: {total:.2f}')


    final = f"{item} - ${price:.2f}"

    display.insert('end', final)






#This part deletes the user input
    user_item.delete(0, 'end')
    user_price.delete(0, 'end')




#Enter button

enter_button = tk.Button(root, bg=bg_color, text='Enter!', command=enter, fg=text_color, activebackground=text_color)
enter_button.grid(column=1, row=4, sticky='ew')





root.bind("<Return>", lambda e: enter())
root.mainloop()


