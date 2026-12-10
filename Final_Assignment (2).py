import random
import tkinter as tk
from tkinter import messagebox
# This stores all rooms and the details
rooms = {
        "Control Room": {
            "description": "The main control center of the station. Warning lights",
            "exits": ["Engine Room", "Med Bay"],
            "item": None,
            "coords": (0,0)
        },
        "Engine Room": {
            "description": "The engines is getting ready to explode.",
            "exits": ["Control Room", "Storage Bay"],
            "item": "Med Pack",
            "coords": (0, 1)
            },
        "Med Bay": {
            "description": "Medical supplies float zero gravity",
            "exits": ["Control Room", "Crew Quarters"],
            "item": "Med Pack",
            "coords": (0,1)
            },
        "Storage Bay": {
            "description": "Crates and equipment are scattered everywhere.",
            "exits": ["Engine Room"],
            "item": "Oxygen Tank",
            "coords": (2,0)
        },
        "Crew Quarters": {
            "description": "Sleeping pods, that makes you sleep against the wall",
            "exits": ["Med Bay" , "Escape Pod"],
            "item": None,
            "coords": (0, 2)
        },
        "Escape Pod": {
            "description": "The escape pod is ready for lunch.",
            "exits": ["Crew Quarters"],
            "item": None,
            "coords": (1,2)
        }
    
    
}
# List of rooms that contain oxygen
possible_rooms = ["Control Room", "Engine Room", "Storage Bay"]
# Randomly choose a room
oxygen_room = random.choice(possible_rooms)
# Place oxygen tank in that room
rooms[oxygen_room]["item"] = "Oxygen Tank"

def show_intro():
     # Display menu options in Command line interface
    print("\n=============================================================")
    print("                     SPACE ESCAPE ADVENTURE                    ")
    print("\n=============================================================")
    print("You are an astronaunt trapped on a damaged space station.")
    print("Your oxygen is slowly running out.")
    print("Explore rooms, collect items, and find the escape pod.")
    print("\nInstructions:")
    print("- Choose actions by entering menu numbers")
    print("- Each turn uses oxygen")
    print("- Escape before oxygen reaches zero")
    input("\nPress Enter to begin your mission...")

def show_menu(current_room, oxygen):
    # Displays menu options in Command line interface 
    print("\n--------------------------------------------------------------")
    print(f"Room: {current_room}")
    print(f"Oxygen: {oxygen}")
    print(rooms[current_room]["description"])

    exits = rooms[current_room]["exits"]
    for i, room in enumerate(exits, start=1):
        print(f"{i}. Move to {room}")

    option_number = len(exits) + 1

    if rooms[current_room]["item"] is not None:
        print(f"{option_number}. Pick up oxygen tank")
        option_number += 1

    print(f"{option_number}. Quit")

    return input("Choose an option: ")
    
def move_player(current_room, choice):
    # Moves player to selected room
    exits = rooms[current_room]["exits"]
    index = int(choice) - 1

    if index < 0 or index >= len(exits):
        print("Invalid move.")
        return current_room
        
    return exits[index]
    
def pick_up_item(current_room, inventory):
        # Adds oxygen tank to inventory
        item = rooms[current_room]["item"]

        if item is not None:
            inventory.append(item)
            rooms[current_room]["item"] = None
            print("You picked up an oxygen tank!")
            return True
        
        print("There is nothing to pick up here.")
        return False
    
def main():
        # Show the opening screen
        show_intro()

        current_room = "Control Room"
        oxygen = 50
        inventory = []
        game_running = True
        # Main loop runs until the game ends
        while game_running:
            choice = show_menu(current_room, oxygen)
            exits_count = len(rooms[current_room]["exits"])

            # Handle movement choices
            if choice.isdigit():
                choice_num = int(choice)

                if choice_num <= exits_count:
                    current_room = move_player(current_room, choice)

                elif rooms[current_room]["item"] and choice_num == exits_count + 1:
                    if pick_up_item(current_room, inventory):
                        oxygen = 50 
                        print("Oxygen refilled!")

                else:
                    game_running = False
            # reduce oxygen every turn
            oxygen -= 10
            
            # Check for oxygen depletion
            if oxygen <= 0:
                print("\nYou ran out of oxygen. Game Over.")
                game_running = False

            if current_room == "Escape Pod":
                print("\n You reached the escape pod. You Win!")
                game_running = False

        print("\n Thanks for playing!")

current_room_gui = "Control Room"
oxygen_gui = 50
inventory_gui = []

def start_gui():
    #Create GUI window
    global current_room_gui, oxygen_gui
    window = tk.Tk()
    window.title("Space Escape Adventure")
    window.geometry("500x350")

    status_label = tk.Label(
        window,
        text="",
        wraplength=460,
        justify="left",
        font=("Arial",12)
    )
    status_label.pack(pady=10)

    # Frame to hold buttons
    button_frame = tk.Frame(window)
    button_frame.pack(pady=10)

    def update_display():
        status_label.config(
            text=f"Room: {current_room_gui}\n"
            f"Oxygen: {oxygen_gui}\n\n"
            f"{rooms[current_room_gui]['description']}"
        )

        # remove old buttons
        for widget in button_frame.winfo_children():
            widget.destroy()
        
        # Movement buttons  
        for room in rooms[current_room_gui]["exits"]:
            tk.Button(
                button_frame,
                text=f"Go to {room}",
                command=lambda r=room: move_gui(r)
            ).pack(fill="x", pady=2)
        # Pickup buttons
        if rooms[current_room_gui]["item"] is not None:
            tk.Button(
                button_frame,
                text="Pick up oxygen tank",
                command=pickup_gui
            ).pack(fill="x", pady=2)
        # Quit Button
        tk.Button(
            button_frame,
            text="Quit",
            command=window.destroy
        ).pack(fill="x", pady=2)

    def move_gui(room):
        # Handles movement in GUI
        global current_room_gui, oxygen_gui

        current_room_gui = room
        oxygen_gui -= 10

        if oxygen_gui <= 0:
            messagebox.showinfo("Game Over", "You ran out of oxygen.")
            window.destroy()
            return
        
        if current_room_gui == "Escape Pod":
            messagebox.showinfo("You Win!", "You escaped the station!")
            window.destroy()
            return
        update_display()

    def pickup_gui():
        # Handles oxygen pickup in GUI
        global oxygen_gui
        
        if pick_up_item(current_room_gui, inventory_gui):
            oxygen_gui = 50
            messagebox.showinfo("Success", "Oxygen refilled!")
        
        update_display()
    
    update_display()
    window.mainloop()

start_gui()


