import json ,random ,os
from rich import print

def get_state():
    json_file = os.path.join("State Game","states.json")
    with open(json_file, "r") as f:
        data = json.load(f)

    state_data = random.choice(data)
    state_iso = state_data['iso']
    # state_name = state_data['state']


    picture_file = os.path.join("State Game","mapsicon-master","us",state_iso, "1024.png")
    flask_picture_file = f"mapsicon-master/us/{state_iso}/1024.png"
    
    return flask_picture_file,state_data




# print("[bold red]Press '0' with the state image open to close the picture.[/bold red]")

# cv2.imshow("image",img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# maxGuesses = 3
# guessCount = 1

# while guessCount <= int(maxGuesses):
#     team_guess = input("")
#     if team_guess.lower() == state_name.lower():
#         print(f"[bold yellow]Correct! The state was {state_name}![/bold yellow]")

#         sys.exit()

#     else:
#         print("[bold red]Incorrect guess. Check your spelling if you are sure it is correct.[/bold red]")
#         guessCount+=1

# print(f"\n[bold yellow]The state was {state_name}, you were unable to find the answer in {maxGuesses} guesses.[/bold yellow]")






