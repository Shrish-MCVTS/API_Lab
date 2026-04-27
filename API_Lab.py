import requests

def getPokeData(pokName):
    response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{pokName}')
    status = response.status_code
    data = response.json()
    abilities = []
    for abi in data['abilities']:
        abilities.append(abi['ability']['name'])
    if status == 200:
        print(f'{pokName}\'s abilities are {", ".join(abilities)}')
    else:
        print("Couldn't connect to the server!")


def main():
    
    try:
        pok = input("Pick a pokemom:")
        getPokeData(pok)
    except:
        print("That Pokemon doesnt exist!")

main()