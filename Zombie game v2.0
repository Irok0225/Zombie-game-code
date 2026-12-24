import time
import random


def typewriter(text, delay=0.005):
    """Fast, online-compiler-friendly typewriter effect."""
    for char in str(text):
        print(char, end="", flush=True)
        if delay > 0:
            time.sleep(delay)
    print()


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


def display_bag(material_list):
    print("--- 5-Slot Bag ---")
    for i in range(len(material_list)):
        print(f"Slot {i + 1}: {material_list[i][0]}")
    print("------------------\n")


def use_water(material_list, water_liters, amount=2):
    """Subtracts water, updates Slot 1, and warns the player."""
    water_liters = max(0, water_liters - amount)
    material_list[0][0] = f"{water_liters}L of water" if water_liters > 0 else "empty (NO WATER!)"
    print(f"[Thirst] You drank {amount}L of water. Water left: {water_liters}L")
    return water_liters


def check_game_over(health, water_liters):
    if health <= 0:
        typewriter("GAME OVER! You were killed by zombies/wounds.")
        return True
    if water_liters <= 0:
        typewriter("GAME OVER! You ran out of water and died of dehydration.")
        return True
    return False


DIFFICULTIES = {
    "easy": {
        "ammo": 8,
        "water": 16,
        "miss_chance": 0.05,
        "crit_chance": 0.35,
        "run_chance": 0.70,
        "bandage_heal": 50,
        "water_heal": 30,
        "z_hp_mult": 0.8,
        "z_dmg_mult": 0.75,
        "label": "EASY",
    },
    "normal": {
        "ammo": 6,
        "water": 12,
        "miss_chance": 0.10,
        "crit_chance": 0.25,
        "run_chance": 0.50,
        "bandage_heal": 40,
        "water_heal": 25,
        "z_hp_mult": 1.0,
        "z_dmg_mult": 1.0,
        "label": "NORMAL",
    },
    "hardcore": {
        "ammo": 4,
        "water": 10,
        "miss_chance": 0.25,
        "crit_chance": 0.15,
        "run_chance": 0.30,
        "bandage_heal": 30,
        "water_heal": 20,
        "z_hp_mult": 1.2,
        "z_dmg_mult": 1.25,
        "label": "HARDCORE",
    },
}


def choose_difficulty():
    typewriter("Choose difficulty mode:")
    print("  - easy     (More ammo & water, weaker zombies, high crit/run chance)")
    print("  - normal   (Balanced survival experience)")
    print("  - hardcore (Scarce supplies, tough zombies, high risk)")
    while True:
        choice = input("Enter difficulty (easy / normal / hardcore): ").strip().lower()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Invalid choice! Please type 'easy', 'normal', or 'hardcore'.")


def zombie_fight(health, material_list, ammo, water_liters, diff, zombie_name="zombie", min_hp=35, max_hp=55, z_min_dmg=7, z_max_dmg=15, allow_run=True):
    scaled_min_hp = max(15, int(min_hp * diff["z_hp_mult"]))
    scaled_max_hp = max(scaled_min_hp + 5, int(max_hp * diff["z_hp_mult"]))
    scaled_min_dmg = max(3, int(z_min_dmg * diff["z_dmg_mult"]))
    scaled_max_dmg = max(scaled_min_dmg + 2, int(z_max_dmg * diff["z_dmg_mult"]))

    zombie_hp = random.randint(scaled_min_hp, scaled_max_hp)
    typewriter(f"\n*** A {zombie_name} attacks you! ***")
    typewriter(f"FIGHT START [{diff['label']}]! HP: {health} | Water: {water_liters}L | Ammo: {ammo} | {zombie_name.title()} HP: {zombie_hp}\n")

    while zombie_hp > 0 and health > 0 and water_liters > 0:
        options = "shoot / melee / bandage / water / run" if allow_run else "shoot / melee / bandage / water"
        action = input(f"Choose action ({options}): ").strip().lower()

        if action == "shoot":
            if ammo <= 0:
                typewriter("CLICK! You are out of ammo! Pick another action.")
                continue
            ammo -= 1
            if random.random() < diff["miss_chance"]:
                typewriter(f"You fired your glock... and MISSED! (Ammo left: {ammo})")
            else:
                dmg = random.randint(18, 32)
                if random.random() < diff["crit_chance"]:
                    dmg *= 2
                    typewriter(f"CRITICAL HEADSHOT! You dealt {dmg} damage! (Ammo left: {ammo})")
                else:
                    typewriter(f"BANG! You shot the {zombie_name} for {dmg} damage! (Ammo left: {ammo})")
                zombie_hp -= dmg

        elif action == "melee":
            dmg = random.randint(12, 22)
            if random.random() < diff["crit_chance"]:
                dmg *= 2
                typewriter(f"CRITICAL HIT! You smashed the {zombie_name} for {dmg} damage!")
            else:
                typewriter(f"You swung hard and hit the {zombie_name} for {dmg} damage!")
            zombie_hp -= dmg

        elif action == "bandage":
            found_slot = None
            for i in range(len(material_list)):
                if material_list[i][0] == "bandage":
                    found_slot = i
                    break

            if found_slot is not None:
                material_list[found_slot][0] = "empty slot"
                heal = diff["bandage_heal"]
                health = min(100, health + heal)
                typewriter(f"You used a bandage and recovered {heal} HP! Current HP: {health}")
            else:
                typewriter("No bandages left in your bag! Pick another action.")
                continue

        elif action == "water":
            if water_liters >= 2:
                water_liters = use_water(material_list, water_liters, 2)
                heal = diff["water_heal"]
                health = min(100, health + heal)
                typewriter(f"You gulped down water and recovered {heal} HP! Current HP: {health}")
            else:
                typewriter("Not enough water left to heal! Pick another action.")
                continue

        elif action == "run" and allow_run:
            if random.random() < diff["run_chance"]:
                typewriter(f"Nice dodge! You slipped past the {zombie_name} and escaped!")
                return health, ammo, water_liters
            else:
                typewriter(f"You tried to run, but the {zombie_name} grabbed you!")

        else:
            print(f"Invalid action! Type one of: {options}")
            continue

        if zombie_hp > 0:
            z_dmg = random.randint(scaled_min_dmg, scaled_max_dmg)
            health -= z_dmg
            typewriter(f"The {zombie_name} slashes you for {z_dmg} damage!")
            print(f"--> Your HP: {max(0, health)} | Water: {water_liters}L | Ammo: {ammo} | {zombie_name.title()} HP: {zombie_hp}\n")
        else:
            typewriter(f"The {zombie_name} collapses! You defeated it!\n")

    return health, ammo, water_liters


restart = True

while restart:
    typewriter("=== Zombie Virus Survival Game 5.0 ===")
    diff = choose_difficulty()
    print()
    typewriter(f"Mode selected: {diff['label']}. Good luck!")
    typewriter("You start in your apartment block.")

    current_day = 1
    health = 100
    distance = 1000
    ammo = diff["ammo"]
    water_liters = diff["water"]

    material_list = [
        [f"{water_liters}L of water"],
        ["5 days worth of food"],
        ["glock"],
        ["bandage"],
        ["empty slot"]
    ]

    typewriter(f"Day {current_day} | HP: {health} | Ammo: {ammo} | Water: {water_liters}L | Distance: {distance}m\n")
    display_bag(material_list)

    city_map = [
        ["APT", "Alley", "Roof"],
        ["House", "Office", "Street"],
        ["Clinic", "Store", "Objective"]
    ]
    player_row, player_col = 0, 0
    display_map(city_map, player_row, player_col)

    # --- CHOICE 1 ---
    typewriter("Zombies are in front of the apartment door! Choose an escape route now!")
    while True:
        action = input("Do you go through the window or the roof? ").strip().lower()
        if action == "window":
            health -= 25
            distance = 750
            player_row, player_col = 0, 1
            print()
            typewriter("Oof. You dropped into the alley and twisted your ankle (-25 HP).")
            health, ammo, water_liters = zombie_fight(
                health, material_list, ammo, water_liters, diff, "alley zombie", 35, 50, 7, 14
            )
            water_liters = use_water(material_list, water_liters, 2)
            print("Current health:", max(0, health), "| Distance:", distance)
            display_map(city_map, player_row, player_col)
            break
        elif action == "roof":
            distance = 1100
            player_row, player_col = 0, 2
            water_liters = use_water(material_list, water_liters, 2)
            print()
            typewriter("You climbed to the roof and drank 2L of water from exhaustion.")
            health, ammo, water_liters = zombie_fight(
                health, material_list, ammo, water_liters, diff, "rooftop zombie", 30, 45, 7, 13
            )
            print("Current health:", max(0, health), "| Distance:", distance)
            display_map(city_map, player_row, player_col)
            break
        else:
            print("Invalid choice! Please type 'window' or 'roof'.")

    # --- CHOICE 2 ---
    if not check_game_over(health, water_liters):
        display_bag(material_list)
        typewriter("Night's falling! Find somewhere to sleep now!")
        while True:
            action = input("Office or rowhouses? ").strip().lower()
            if action == "office":
                distance = 900
                player_row, player_col = 1, 1
                print()
                typewriter("Oof. Two zombies ambush you in the dark office! Fight for your life!")
                for wave in range(1, 3):
                    if check_game_over(health, water_liters):
                        break
                    typewriter(f"\n--- OFFICE AMBUSH {wave} of 2 ---")
                    health, ammo, water_liters = zombie_fight(
                        health, material_list, ammo, water_liters, diff,
                        zombie_name=f"office zombie #{wave}", min_hp=35, max_hp=45,
                        z_min_dmg=8, z_max_dmg=14, allow_run=True
                    )
                if health > 0 and water_liters > 0:
                    water_liters = use_water(material_list, water_liters, 2)
                    typewriter("You survived the office ambush!")
                print("Current health:", max(0, health), "| Distance:", distance)
                display_map(city_map, player_row, player_col)
                break
            elif action == "rowhouses":
                health -= 15
                distance = 700
                player_row, player_col = 1, 0
                water_liters = use_water(material_list, water_liters, 2)
                print()
                typewriter("Another survivor mistook you for a zombie. You got grazed (-15 HP).")
                print("Current health:", max(0, health), "| Distance:", distance)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'office' or 'rowhouses'.")

    # --- CHOICE 3 ---
    if not check_game_over(health, water_liters):
        typewriter("The survivor has many items. Do you steal from him and run away, or do you stay?")
        while True:
            action = input("Steal&run or stay? ").strip().lower()
            if action == "steal&run":
                distance = 500
                player_row, player_col = 1, 2
                material_list[4][0] = "bandage"
                ammo += 2
                water_liters += 2
                material_list[0][0] = f"{water_liters}L of water"
                print()
                typewriter("Nice steal! You got a bandage, 2 bullets, and 2L of water!")
                display_bag(material_list)
                display_map(city_map, player_row, player_col)
                break
            elif action == "stay":
                distance = 700
                player_row, player_col = 1, 0
                print()
                typewriter("The survivor turns into a zombie right in front of you! Fight him off!")
                health, ammo, water_liters = zombie_fight(
                    health, material_list, ammo, water_liters, diff,
                    zombie_name="turned survivor zombie", min_hp=45, max_hp=65,
                    z_min_dmg=10, z_max_dmg=16, allow_run=False
                )
                if health > 0 and water_liters > 0:
                    ammo += 2
                    typewriter("You put him down and looted 2 bullets from his body!")
                print("Current health:", max(0, health), "| Distance:", distance)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'steal&run' or 'stay'.")

    # --- CHOICE 4 ---
    if not check_game_over(health, water_liters):
        typewriter("Your bullet wound is infected. Treat it now.")
        while True:
            action = input("Clinic or store? ").strip().lower()
            if action == "clinic":
                health -= 15
                distance = 300
                player_row, player_col = 2, 0
                print()
                typewriter("The rotten floor gives out beneath you (-15 HP), and a crawler lunges at you!")
                if health > 0:
                    health, ammo, water_liters = zombie_fight(
                        health, material_list, ammo, water_liters, diff,
                        zombie_name="clinic crawler zombie", min_hp=40, max_hp=60,
                        z_min_dmg=8, z_max_dmg=16, allow_run=False
                    )
                if health > 0 and water_liters > 0:
                    water_liters = use_water(material_list, water_liters, 2)
                    typewriter("You climbed out of the clinic alive!")
                print("Current health:", max(0, health), "| Water:", water_liters)
                display_map(city_map, player_row, player_col)
                break
            elif action == "store":
                health -= 5
                distance = 300
                player_row, player_col = 2, 1
                water_liters = use_water(material_list, water_liters, 2)
                print()
                typewriter("You treated the wound with Vodka (-5 HP) and drank 2L of water.")
                print("Current health:", max(0, health), "| Water:", water_liters)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'clinic' or 'store'.")

    # --- CHOICE 5 ---
    if not check_game_over(health, water_liters):
        display_bag(material_list)
        typewriter("Stay in the store or move out to the objective building?")
        while True:
            action = input("Building or stay? ").strip().lower()
            if action == "building":
                health, ammo, water_liters = zombie_fight(
                    health, material_list, ammo, water_liters, diff,
                    zombie_name="giant boss zombie", min_hp=60, max_hp=80,
                    z_min_dmg=10, z_max_dmg=18, allow_run=False
                )
                distance = 0
                player_row, player_col = 2, 2
                print()
                if not check_game_over(health, water_liters):
                    typewriter(f"YOU DID IT on {diff['label']} mode! You defeated the boss and reached the objective building!")
                print("Final health:", max(0, health), "| Water left:", water_liters)
                display_map(city_map, player_row, player_col)
                break

            elif action == "stay":
                typewriter("\nA HORDE breaks into the store! You must survive 3 zombies in a row to live!")
                for wave in range(1, 4):
                    if check_game_over(health, water_liters):
                        break
                    typewriter(f"\n--- AMBUSH WAVE {wave} of 3 ---")
                    health, ammo, water_liters = zombie_fight(
                        health, material_list, ammo, water_liters, diff,
                        zombie_name=f"store ambush zombie #{wave}", min_hp=35, max_hp=50,
                        z_min_dmg=8, z_max_dmg=15, allow_run=False
                    )
                print()
                if not check_game_over(health, water_liters):
                    typewriter(f"IMPOSSIBLE!! You survived all 3 zombies on {diff['label']} mode and lived to see sunrise!")
                    if random.random() < 0.35:
                        typewriter("A rescue helicopter spotted your smoke and saved you! LEGENDARY WIN!")
                    else:
                        typewriter("You limped over to the objective building at dawn. You survived!")
                print("Final health:", max(0, health), "| Water left:", water_liters)
                display_map(city_map, player_row, player_col)
                break
            else:
                print("Invalid choice! Please type 'building' or 'stay'.")

    again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        restart = False
        typewriter("Thankya for playin!!")
