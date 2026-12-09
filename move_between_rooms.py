"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
# 1. Display the current room.
# 2. Prompt for a movement command or "exit".
# 3. Branch for a valid move, exit, or invalid input.
# 4. Update the room only after a valid movement command.
# 5. Continue until the required exit condition is reached.
while current_room != "exit":
    print(f"\nYou are in the {current_room}.")
    command = input("Enter a command (e.g., 'go south' or 'exit'): ").strip().lower()

    if command == "exit":
        current_room = "exit"
        print("Exiting game.")
    else:
        parts = command.split()
        if len(parts) == 2 and parts[0] == "go":
            direction = parts[1]
        elif len(parts) == 1:
            direction = parts[0]
        else:
            direction = ""

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("Invalid command or direction.")

# TODO: Run and debug all milestone cases in prototype/README.md.
