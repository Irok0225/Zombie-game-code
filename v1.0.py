import time

def typewriter(text, delay=0.03):
    for char in str(text):
        print(char, end="", flush=True)
        time.sleep(delay)
    print()  # Indented so it prints a newline after the text finishes


def display_map(city_map, player_row, player_col):
    for r in range(len(city_map)):
        for c in range(len(city_map[r])):
            if r == player_row and c == player_col:
                print("[ You ]", end="")
            else:
                print("[" + city_map[r][c].center(7) + "]", end="")
        print()
    print("This is the map. You are currently at:", city_map[player_row][player_col])
    print()


def check_game_over(health):
    if health <= 0:
        typewriter("GAME OVER! Your health reached 0.")
        return True
    return False


restart = True

while restart:
    typewriter("Zombie virus survival game 1.0 start.")
    typewriter("You start in your apartment block.")

    current_day = 1
    health = 100
    distance = 1000

    typewriter(f"Current day = {current_day}. Reach objective building in 10 days.")
    typewriter(f"Current health = {health}. If health reaches 0, game over.")
    typewriter(f"Distance to objective is {distance}m. Reach objective in 10 days.\n")

    typewriter("This is all you have in your 5 Slot bag:")
    item_number = [1, 2, 3, 4, 5]
    material_list = [
        ["10L of water"],
        ["5 days worth of food"],
        ["glock"],
        ["bandage"],
        ["empty slot"]
    ]

    for slot in range(len(material_list)):
        print("Slot", item_number[slot], "is:", material_list[slot][0])
    print()

    city_map = [
        ["APT", "Alley", "Roof"],
        ["House", "Office", "Street"],
        ["Clinic", "Store", "Objective"]
    ]
    player_row = 0
    player_col = 0
    display_map(city_map, player_row, player_col)

    
    typewriter("Zombies are in front of the apartment door! Choose an escape route now!")
    while True:
        action = input("Do you go through the window or the roof? ").strip().lower()
        if action == "window":
            health -= 80
            distance = 750
            player_row, player_col = 0, 1
            print()
            typewriter("Oof. Fell 5 stories.")
            print("Current health:", health)
            print("Current distance to objective:", distance)
            display_map(city_map, player_row, player_col)
            break
        elif action == "roof":
            distance = 1100
            player_row, player_col = 0, 2
            material_list[0][0] = "8L of water"
            print()
            typewriter("Great choice. Bag was too heavy so you dropped 2L of water accidentally. You are a bit further away from the objective, but at least you are safe.")
            print("Current health:", health)
            print("Current distance to objective:", distance)
            display_map(city_map, player_row, player_col)
            break
        else:
            print("Invalid choice! Please type 'window' or 'roof'.")

   
    if not check_game_over(health):
        typewriter("Night's falling! Find somewhere to sleep now!")
        while True:                   
        
            action = input("Office or rowhouses? ").strip().lower()
            if action == "office":
                health -= 100
                distance = 900
                player_row, player_col = 1, 1
                print()
                typewriter("Oof. Zombies attacked at night.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            elif action == "rowhouses":
                health -= 25                                
                distance = 700
                player_row, player_col = 1, 0
                print()
                typewriter("Another survivor mistook you for a zombie. You got shot.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'office' or 'rowhouses'.")

    
    if not check_game_over(health):
        typewriter("The survivor has many items. Do you steal from him and run away, or do you work with him?")
        while True:
            action = input("Steal&run or stay? ").strip().lower()
            if action == "steal&run":
                distance = 500
                player_row, player_col = 1, 2
                material_list[4][0] = "bandage"
                print()
                typewriter("Good choice. Got a bandage.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            elif action == "stay":
                health -= 100
                distance = 700
                player_row, player_col = 1, 0
                print()
                typewriter("The survivor turned into a zombie and killed you. GGs.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'steal&run' or 'stay'.")

    
    if not check_game_over(health):
        typewriter("Your bullet wound is infected. Treat it now.")
        while True:
            action = input("Clinic or store? ").strip().lower()
            if action == "clinic":
                health -= 100
                distance = 300
                player_row, player_col = 2, 0
                print()
                typewriter("You stepped on the floor and it gave out. You died.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            elif action == "store":
                health -= 5
                distance = 300
                player_row, player_col = 2, 1
                print()
                typewriter("You treated the wound with Vodka. -5 health because of the pain.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'clinic' or 'store'.")

   
    if not check_game_over(health):
        typewriter("Stay in the store or move out to the objective building?")
        while True:
            action = input("Building or stay? ").strip().lower()
            if action == "building":
                health -= 10
                distance = 0
                player_row, player_col = 2, 2
                print()
                if not check_game_over(health):
                    typewriter("You reached the objective! Good job, you survived!")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                break 
            elif action == "stay":
                health -= 100
                distance = 300
                player_row, player_col = 2, 1
                print()
                typewriter("You got attacked by zombies. You managed to fight them off, but you are bleeding heavily. You watch the objective building as you slowly die.")
                print("Current health:", health)
                print("Current distance to objective:", distance)
                display_map(city_map, player_row, player_col)
                check_game_over(health)
                break
            else:
                print("Invalid choice! Please type 'building' or 'stay'.")

    
    again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        restart = False
        typewriter("Thankya for playin!!")
    
                    
