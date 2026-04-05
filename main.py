import random
from colorama import Fore, init

init(autoreset=True)

places = {
    "beach": ["Bali", "Maldives", "Goa"],
    "mountain": ["Himalayas", "Alps", "Rockies"],
    "city": ["Paris", "Tokyo", "New York","London","Uttar Pradesh"]
    
}

jokes = [
    "Why did the computer go to the doctor? It had a virus!",
    "Why don’t programmers like nature? Too many bugs!",
    "What do computers eat? microCHIPS"
]

def suggest_place():
    print(Fore.CYAN + "Beach, mountain or city?")
    choice = input(Fore.YELLOW + "You: ").lower()
    
    if choice in places:
        print(Fore.GREEN + "You can visit: " + random.choice(places[choice]))
    else:
        print(Fore.RED + "Sorry, I don't know that type.")

def tell_joke():
    print(Fore.MAGENTA + random.choice(jokes))

print(Fore.CYAN + "Hello! I am TravelBot 😊")

while True:
    user = input(Fore.YELLOW + "You: ").lower()

    if "travel" in user or "place" in user:
        suggest_place()
    elif "joke" in user:
        tell_joke()
    elif user == "exit" or user == "bye":
        print(Fore.CYAN + "Goodbye! ✈️")
        break
    else:
        print(Fore.RED + "Try saying: travel, joke, or exit")