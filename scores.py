import tkinter as tk


def start(data):
    root = tk.Tk()
    root.configure(bg="white")
    
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    listbox = tk.Listbox(root, yscrollcommand=scrollbar.set)
    i = 0


        
    for i, entry in enumerate(data, 1):
        name = entry["name"]
        score = entry["score"]
        date = entry["date"]
        listbox.insert(tk.END, f"{i}. {name}: {score} flips  | {date}")

    listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    scrollbar.config(command=listbox.yview)
    root.mainloop()
    
    
