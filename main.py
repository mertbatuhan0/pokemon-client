import httpx

def get_pokemon(name):
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"

    with httpx.Client() as client:
        response = client.get(url)
        if response.status_code == 200:
            data = response.json()
            print(f"Pokemon: {data['name'].capitalize()}")
            print(f"Height: {data['height']} | Weight: {data['weight']}")
        else:
            print("Error: Pokemon not found!")


if __name__ == "__main__":
    get_pokemon("pikachu")