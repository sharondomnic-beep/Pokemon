import json

# Opening up our pokedex file
with open('pokedex.json', 'r') as in_file:
    pokedex = json.load(in_file)

# Main menu for user interaction
def user_interface():

    print("******** POKEDEX ********\n")

    while True:
        print("______ MENU ______")
        print("1: List all pokemon")
        print("2: List pokemon by type")
        print("3: Get a pokemon")
        print("4: Get pokemon evolutions")
        print("0: Quit")

        choice = input("Make a selection: ")

        if choice == "1":
            list_all()
        elif choice == "2":
            list_by_type()
        elif choice == "3":
            display_pokemon()
        elif choice == "4":
            get_evolutions()
        elif choice == "0":
            break
        else:
            print("Invalid Selection")

# Returns a list of pokemon names (optionally filtered by type)
def get_pokemon(type='all'):
    if type == "all":
        names = [p['name'] for p in pokedex['pokemon']]
    else:
        names = [p['name'] for p in pokedex['pokemon'] if type in p['type']]

    return names

# Lists all pokemon
def list_all():
    print("\n")
    names = get_pokemon()
    for i, name in enumerate(names):
        print(f"{i + 1}: {name}")
    print("\n")

# Lists pokemon by type
def list_by_type():
    print("\n")
    poke_type = input("Give a type: ")
    names = get_pokemon(poke_type)
    print(f"{poke_type} pokemon:")
    for i, name in enumerate(names):
        print(f"{i + 1}: {name}")
    print("\n")


# Displays full information about a specific pokemon
def display_pokemon():
    print("\n")
    name = input("Enter Pokemon name: ").lower()

    # Search through pokedex
    for p in pokedex['pokemon']:
        if p['name'].lower() == name:

            print("\nPokemon Found:")
            print(f"Name: {p['name']}")
            print(f"ID: {p['id']}")
            print(f"Type: {', '.join(p['type'])}")
            print(f"Height: {p['height']}")
            print(f"Weight: {p['weight']}")
            print(f"Candy: {p.get('candy', 'N/A')}")

            print("\n")
            return

    # If not found
    print("Pokemon not found.\n")


# Displays evolutions of a specific pokemon
def get_evolutions():
    print("\n")
    name = input("Enter Pokemon name: ").lower()

    # Search through pokedex
    for p in pokedex['pokemon']:
        if p['name'].lower() == name:

            print(f"\nEvolutions for {p['name']}:")

            # Check for next evolutions
            if 'next_evolution' in p:
                for evo in p['next_evolution']:
                    print(f"- {evo['name']}")
            else:
                print("This Pokemon has no further evolutions.")

            print("\n")
            return

    # If not found
    print("Pokemon not found.\n")

# Run the program
user_interface()
