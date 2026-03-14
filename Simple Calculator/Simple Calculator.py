import tkinter as tk

root = tk.Tk()
root.title("Simple Calc")
root.geometry("300x400")
root.configure(bg="#1a1a1a")

entry = tk.Entry(root, font=("Arial", 24), bg="#2b2b2b", fg="white", justify="right", borderwidth=0)
entry.pack(fill="x", padx=10, pady=20)


def button_click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))


def clear():
    entry.delete(0, tk.END)


def calculate():
    user_input = entry.get()

    if user_input == "6+7":
        entry.delete(0, tk.END)
        entry.insert(0, "Kilikili")
    else:
        try:
            result = eval(user_input)
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")


button_frame = tk.Frame(root, bg="#1a1a1a")
button_frame.pack(expand=True, fill="both")

tk.Button(button_frame, text="7", bg="#333333", fg="white", command=lambda: button_click(7)).grid(row=0, column=0,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="8", bg="#333333", fg="white", command=lambda: button_click(8)).grid(row=0, column=1,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="9", bg="#333333", fg="white", command=lambda: button_click(9)).grid(row=0, column=2,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="/", bg="#1f538d", fg="white", command=lambda: button_click("/")).grid(row=0, column=3,
                                                                                                    sticky="nsew")

tk.Button(button_frame, text="4", bg="#333333", fg="white", command=lambda: button_click(4)).grid(row=1, column=0,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="5", bg="#333333", fg="white", command=lambda: button_click(5)).grid(row=1, column=1,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="6", bg="#333333", fg="white", command=lambda: button_click(6)).grid(row=1, column=2,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="*", bg="#1f538d", fg="white", command=lambda: button_click("*")).grid(row=1, column=3,
                                                                                                    sticky="nsew")

tk.Button(button_frame, text="1", bg="#333333", fg="white", command=lambda: button_click(1)).grid(row=2, column=0,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="2", bg="#333333", fg="white", command=lambda: button_click(2)).grid(row=2, column=1,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="3", bg="#333333", fg="white", command=lambda: button_click(3)).grid(row=2, column=2,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="-", bg="#1f538d", fg="white", command=lambda: button_click("-")).grid(row=2, column=3,
                                                                                                    sticky="nsew")

tk.Button(button_frame, text="C", bg="#444444", fg="white", command=clear).grid(row=3, column=0, sticky="nsew")
tk.Button(button_frame, text="0", bg="#333333", fg="white", command=lambda: button_click(0)).grid(row=3, column=1,
                                                                                                  sticky="nsew")
tk.Button(button_frame, text="=", bg="#1f538d", fg="white", command=calculate).grid(row=3, column=2, sticky="nsew")
tk.Button(button_frame, text="+", bg="#1f538d", fg="white", command=lambda: button_click("+")).grid(row=3, column=3,
                                                                                                    sticky="nsew")

for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)
    button_frame.grid_rowconfigure(i, weight=1)

root.mainloop()