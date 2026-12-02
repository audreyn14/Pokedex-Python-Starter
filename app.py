import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
# Add a language choice feature and print the pokemons name based on the user input
#revisit
def pokedex(pokemon_list):
    lang=input("What language would you like? 1 for English, 2 for Japanese, 3 for Chinese, or 4 for French: ")
    for pokemon in data:
        if lang=="1":
            print(pokemon["name"]["english"])
        elif lang=="2":
            print(pokemon["name"]["japanese"])
        elif lang=="3":
            print(pokemon["name"]["chinese"])
        elif lang=="4":
            print(pokemon["name"]["french"])
        else:
            print("Invalid input")
            break
#pokedex(data)


# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
def pokemon_type(pokemon_list):
    pokemon_history=[]
    x=input("What type?").capitalize()     
    for pokemon in data:     
        if x in pokemon["type"]:
            pokemon_history.append(pokemon["name"]["english"])
    if pokemon_history:
        print(pokemon_history)
    else:
        print("No pokemon of that type.")
#pokemon_type(data)


#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
#fix?
def pokemon_name(pokemon_list):
    search_name=input("What pokemon?")
    matches=[]
    for pokemon in data:
        names=pokemon["name"]["english"]
        if search_name.lower() in names.lower():
            matches.append(names)
    if matches:
        print(matches)
    else:
        print("No pokemon found.")
#pokemon_name(data)
<<<<<<< HEAD
#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
import json
=======


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
import json
pokemove = open("./moves.json", encoding="utf8")
moves = json.load(pokemove)

def poke_moves(pokemon_list):
#input pokemon
    #search_poke=input("What pokemon?")
#find type
#find moves
#print accuracy, ename, power, pp?
    print(moves)
poke_moves(data)
>>>>>>> 47041fdff2d1e0b6329db3301b0a599a4d487091
