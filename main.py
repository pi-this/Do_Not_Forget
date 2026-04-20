import tkinter as tk
import random
import json
import scores
from datetime import datetime
import time

# next add time to score
# 1. Name: Score , flips, time | date
# put in order by score
# score is calculated by doing something like this 1 flip = 1 score, 20 seconds = 1 score. Still the lowest score is at the top.

data = []

card_flipped = ""
matches = 0
first_card = None
total_flips = 0
timed = False
start_time = None



root = tk.Tk()
tk.Label(root, text="Type your name here:").pack()
entry = tk.Entry(root, width=30)  # Width is in characters
entry.pack()


def get_input():
    global name
    name = entry.get()
    root.destroy()
    
    

tk.Button(root, text="Play", command=get_input).pack()
root.mainloop()




def save():
    global data
    with open("score.json", "w") as f:
        json.dump(data, f)
        
def load():
    global data
    try:
        with open("score.json", "r") as f:
            data = json.load(f)
        data.sort(key=lambda x: x['score'])
    except (FileNotFoundError, json.JSONDecodeError):
        # If file is missing or corrupted, start fresh
        data = [] 
        

image_list = ["Code.png", "CPU.png", "Mouse.png", "Keyboard.png", "fan.png", "Computer.png", "Robot.png", "Binary.png", "Hacker.png", "Passcode.png", "Code.png", "CPU.png", "Mouse.png", "Keyboard.png", "fan.png", "Computer.png", "Robot.png", "Binary.png", "Hacker.png", "Passcode.png"]

random.shuffle(image_list)
def flip(name):
    global card_flipped, matches, image_list, first_card, total_flips, timed, start_time
    total_flips += 1
    flip_amount.config(text=f"flips: {total_flips}")
    
    if timed == False:
        # Use perf_counter() for high precision
        start_time = time.perf_counter()
        timed = True
    else:
        
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time

        print(f"Elapsed time: {elapsed_time:.2f} seconds")
        
        timed = False
    if name == "c1":
        card = image_list[0]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card1.config(image=img_flipped)
        card1.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card1.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card1.after(1000, lambda: match(card1))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card1
        else: # not a match
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card1.after(1000, lambda: flip_back(card1))
            
            
        matches_amount.config(text=f"matches: {matches}")
            
    if name == "c2":
        card = image_list[1]
        img_flipped = tk.PhotoImage(file=card)
        img_flipped = img_flipped.subsample(15, 15)
        card2.config(image=img_flipped)
        card2.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card2.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card2.after(1000, lambda: match(card2))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card2
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card2.after(1000, lambda: flip_back(card2))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c3":
        card = image_list[2]
        img_flipped = tk.PhotoImage(file=card)
        img_flipped = img_flipped.subsample(15, 15)
        card3.config(image=img_flipped)
        card3.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card3.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card3.after(1000, lambda: match(card3))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card3
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card3.after(1000, lambda: flip_back(card3))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c4":
        card = image_list[3]
        img_flipped = tk.PhotoImage(file=card)
        img_flipped = img_flipped.subsample(15, 15)
        card4.config(image=img_flipped)
        card4.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card4.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card4.after(1000, lambda: match(card4))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card4
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card4.after(1000, lambda: flip_back(card4))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c5":
        card = image_list[4]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card5.config(image=img_flipped)
        card5.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card5.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card5.after(1000, lambda: match(card5))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card5
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card5.after(1000, lambda: flip_back(card5))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c6":
        card = image_list[5]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card6.config(image=img_flipped)
        card6.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card6.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card6.after(1000, lambda: match(card6))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card6
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card6.after(1000, lambda: flip_back(card6))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c7":
        card = image_list[6]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card7.config(image=img_flipped)
        card7.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card7.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card7.after(1000, lambda: match(card7))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card7
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card7.after(1000, lambda: flip_back(card7))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c8":
        card = image_list[7]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card8.config(image=img_flipped)
        card8.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card8.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card8.after(1000, lambda: match(card8))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card8
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card8.after(1000, lambda: flip_back(card8))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c9":
        card = image_list[8]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card9.config(image=img_flipped)
        card9.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card9.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card9.after(1000, lambda: match(card9))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card9
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card9.after(1000, lambda: flip_back(card9))
            
            
        matches_amount.config(text=f"matches: {matches}")
    
    if name == "c10":
        card = image_list[9]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card10.config(image=img_flipped)
        card10.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card10.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card10.after(1000, lambda: match(card10))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card10
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card10.after(1000, lambda: flip_back(card10))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
        
    if name == "c11":
        card = image_list[10]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card11.config(image=img_flipped)
        card11.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card11.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card11.after(1000, lambda: match(card11))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card11
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card11.after(1000, lambda: flip_back(card11))
            
            
        matches_amount.config(text=f"matches: {matches}")
            
    if name == "c12":
        card = image_list[11]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card12.config(image=img_flipped)
        card12.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card12.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card12.after(1000, lambda: match(card12))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card12
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card12.after(1000, lambda: flip_back(card12))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c13":
        card = image_list[12]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card13.config(image=img_flipped)
        card13.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card13.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card13.after(1000, lambda: match(card13))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card13
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card13.after(1000, lambda: flip_back(card13))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c14":
        card = image_list[13]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card14.config(image=img_flipped)
        card14.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card14.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card14.after(1000, lambda: match(card14))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card14
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card14.after(1000, lambda: flip_back(card14))
            
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c15":
        card = image_list[14]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card15.config(image=img_flipped)
        card15.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card15.config(state="disabled")
        if card_flipped == card:
            matches += 1 # match found
            card15.after(1000, lambda: match(card15))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card15
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card15.after(1000, lambda: flip_back(card15))
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c16":
        card = image_list[15]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card16.config(image=img_flipped)
        card16.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card16.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card16.after(1000, lambda: match(card16))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card16
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card16.after(1000, lambda: flip_back(card16))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c17":
        card = image_list[16]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card17.config(image=img_flipped)
        card17.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        
        card17.config(state="disabled")
        
        if card_flipped == card:
            matches += 1 # match found
            card17.after(1000, lambda: match(card17))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card17
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card17.after(1000, lambda: flip_back(card17))
            
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c18":
        card = image_list[17]
        img_flipped = tk.PhotoImage(file=card)
        
        
        img_flipped = img_flipped.subsample(15, 15)
        card18.config(image=img_flipped)
        card18.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card18.config(state="disabled")
        if card_flipped == card:
            matches += 1 # match found
            card18.after(1000, lambda: match(card18))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card18
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card18.after(1000, lambda: flip_back(card18))
            
        matches_amount.config(text=f"matches: {matches}")
        
    if name == "c19":
        card = image_list[18]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card19.config(image=img_flipped)
        card19.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card19.config(state="disabled")
        if card_flipped == card:
            matches += 1 # match found
            card19.after(1000, lambda: match(card19))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card19
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card19.after(1000, lambda: flip_back(card19))
            
        matches_amount.config(text=f"matches: {matches}")
    if name == "c20":
        card = image_list[19]
        img_flipped = tk.PhotoImage(file=card)
        
        img_flipped = img_flipped.subsample(15, 15)
        card20.config(image=img_flipped)
        card20.image = img_flipped  # <--- Essential to prevent garbage collection
        # without preventing garbage collection the image will NOT show
        card20.config(state="disabled")
        if card_flipped == card:
            matches += 1 # match found
            card20.after(1000, lambda: match(card20))
        elif card_flipped == "":
            card_flipped = card # first card of this kind flipped
            first_card = card20
        else:
            all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

            # Then loop through them
            for c in all_cards:
                if c.winfo_exists():
                    c.config(state="disabled")
            card_flipped = ""
            card20.after(1000, lambda: flip_back(card20))
            
        matches_amount.config(text=f"matches: {matches}")
        
def flip_back(card_widget):
    hidden_img = tk.PhotoImage(file="Data.png") # The back of the card
    hidden_img = hidden_img.subsample(15,15)   
    
    all_cards = [card1, card2, card3, card4, card5, card6, card7, card8, card9, card10, 
             card11, card12, card13, card14, card15, card16, card17, card18, card19, card20]

    # Then loop through them
    for c in all_cards:
        if c.winfo_exists():
            c.config(image=hidden_img)
            c.image = hidden_img  # <--- Essential to prevent garbage collection
            c.config(state="normal")
        
        
def match(card):
    global first_card, matches, name, data, card_flipped, total_flips
    card.destroy()
    first_card.destroy()
    first_card = None
    card_flipped = ""
    now = datetime.now().strftime("%A, %m/%d/%Y - %I:%M %p")

    
    if matches == 10:
        print("Game Over.")
        load()
        data.append({"name": name, "date": now,"score": total_flips})
        save()
        load()
        
        scores.start(data)
        
        
        
    


root = tk.Tk()
root.geometry("620x635")
root.configure(bg="white")

p, py = 7, 6


img = tk.PhotoImage(file="Data.png")
img = img.subsample(15,15)
try:
    card1 = tk.Button(root, image=img, command=lambda: flip("c1"))
    card1.grid(row=0, column=1, padx=p, pady=py)
except:
    pass

try:
    card2 = tk.Button(root, image=img, command=lambda: flip("c2"))
    card2.grid(row=0, column=2, padx=p, pady=py)
except:
    pass

try:
    card3 = tk.Button(root, image=img, command=lambda: flip("c3"))
    card3.grid(row=0, column=3, padx=p, pady=py)
except:
    pass

try:
    card4 = tk.Button(root, image=img, command=lambda: flip("c4"))
    card4.grid(row=0, column=4, padx=p, pady=py)
except:
    pass

try:
    card5 = tk.Button(root, image=img, command=lambda: flip("c5"))
    card5.grid(row=0, column=5, padx=p, pady=py)
except:
    pass

try:
    card6 = tk.Button(root, image=img, command=lambda: flip("c6"))
    card6.grid(row=1, column=1, padx=p, pady=py)
except:
    pass

try:
    card7 = tk.Button(root, image=img, command=lambda: flip("c7"))
    card7.grid(row=1, column=2, padx=p, pady=py)
except:
    pass

try:
    card8 = tk.Button(root, image=img, command=lambda: flip("c8"))
    card8.grid(row=1, column=3, padx=p, pady=py)
except:
    pass

try:
    card9 = tk.Button(root, image=img, command=lambda: flip("c9"))
    card9.grid(row=1, column=4, padx=p, pady=py)
except:
    pass

try:
    card10 = tk.Button(root, image=img, command=lambda: flip("c10"))
    card10.grid(row=1, column=5, padx=p, pady=py)
except:
    pass

try:
    card11 = tk.Button(root, image=img, command=lambda: flip("c11"))
    card11.grid(row=2, column=1, padx=p, pady=py)
except:
    pass

try:
    card12 = tk.Button(root, image=img, command=lambda: flip("c12"))
    card12.grid(row=2, column=2, padx=p, pady=py)
except:
    pass

try:
    card13 = tk.Button(root, image=img, command=lambda: flip("c13"))
    card13.grid(row=2, column=3, padx=p, pady=py)
except:
    pass

try:
    card14 = tk.Button(root, image=img, command=lambda: flip("c14"))
    card14.grid(row=2, column=4, padx=p, pady=py)
except:
    pass

try:
    card15 = tk.Button(root, image=img, command=lambda: flip("c15"))
    card15.grid(row=2, column=5, padx=p, pady=py)
except:
    pass

try:
    card16 = tk.Button(root, image=img, command=lambda: flip("c16"))
    card16.grid(row=3, column=1, padx=p, pady=py)
except:
    pass

try:
    card17 = tk.Button(root, image=img, command=lambda: flip("c17"))
    card17.grid(row=3, column=2, padx=p, pady=py)
except:
    pass

try:
    card18 = tk.Button(root, image=img, command=lambda: flip("c18"))
    card18.grid(row=3, column=3, padx=p, pady=py)
except:
    pass

try:
    card19 = tk.Button(root, image=img, command=lambda: flip("c19"))
    card19.grid(row=3, column=4, padx=p, pady=py)
except:
    pass

try:
    card20 = tk.Button(root, image=img, command=lambda: flip("c20"))
    card20.grid(row=3, column=5, padx=p, pady=py)
except:
    pass


matches_amount = tk.Label(root, font=("Arial", 20, "bold"), text=f"matches: {matches}", bg="white")
matches_amount.place(x=460, y=602)

flip_amount = tk.Label(root, font=("Arial", 20, "bold"), text=f"flips: {total_flips}", bg="white")
flip_amount.place(x=10, y=602)



root.mainloop()

