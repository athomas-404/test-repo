import tkinter as tk

## Basic GUI setup
window = tk.Tk()
window.config(bg="#08619b")
window.bind("<Return>", lambda event: check_age())
window.bind("<Escape>", lambda event: window.destroy())

label = tk.Label(window, text="Driving Age Checker", font=35,
                 bg="#08619b",fg="white")
label.pack(side="left", anchor="nw")

button = tk.Button(window, text="X", bg="red", fg="white",
                   command=window.destroy)
button.pack(side="right", anchor="ne")

text = tk.Label(window, text="Please enter your age:", font=20,
                bg="#08619b", fg="white")
text.place(relx=0.5, rely=0.47, anchor="center")

## Entry field for usrinput to grab data
entry = tk.Entry(window)
entry.place(relx=0.5, rely=0.5, anchor="center")

## Program logic to check age and save result
def check_age():
    usrinput = entry.get().strip()

    if not usrinput.isdigit():
        result_label.config(text="Please enter a valid number using only digits.")
        return

    usrinput = int(usrinput)

    if usrinput >18:
        answer = ("Congrats, You can drive!")

    else:
        if usrinput >=16:
            answer = ("You can drive with a G1 license!")
        else:
            answer = ("Sorry you have to wait " + str(18-usrinput) + " years!")

    result_label.config(text=f"{answer}")


## Select button to run the program
select_button = tk.Button(window, text="Enter", bg="#08619b",
                          fg="white", command=check_age)
select_button.place(relx=0.7, rely=0.5, anchor="center")

## Display the result
result_label = tk.Label(window, text="", font=20,
                        bg="#08619b", fg="white")
result_label.place(relx=0.5, rely=0.7, anchor="center")

## Reset the fields and result
def clear_fields():
    entry.delete(0, tk.END)
    result_label.config(text="")

clear = tk.Button(window, text="Clear", bg="#08619b",
                  fg="white", command=clear_fields)
clear.place(relx=0.5, rely=0.8, anchor="center")

window.mainloop()