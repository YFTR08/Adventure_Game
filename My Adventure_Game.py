import random
import time

def get_yes_no_choice(message):
    """
    Function to get a yes/no choice from the user.
    """
    choice = input(message).strip().lower()
    while choice not in ["yes", "no"]:
        choice = input(
            "Invalid choice. Please enter yes or no: "
        ).strip().lower()
    return choice

def generate_random_color():
    """
    Function to generate a random color.
    """
    colors = [
        "red", "orange", "yellow", "green", "blue",
        "purple", "pink", "brown"
    ]
    return random.choice(colors)

# ANSI needs numeric codes, not color names
COLOR_CODES = {
    "red": "31",
    "orange": "38;5;208",
    "yellow": "33",
    "green": "32",
    "blue": "34",
    "purple": "35",
    "pink": "38;5;213",
    "brown": "38;5;130",
}

def print_pause(message, delay_seconds=3):
    """
    Function to print a message with a delay and random color.
    """
    color = generate_random_color()
    formatted_message = f"\033[1;{COLOR_CODES[color]}m{message}\033[0m"
    print(formatted_message)
    time.sleep(delay_seconds)

def handle_random_event(score):
    """
    Function to handle random events and modify score.
    """
    event = random.randint(1, 10)

    if event == 1:
        print_pause(
            "A sudden storm hits! You seek shelter and lose some time."
        )
        score -= 1
        print_pause(
            f"Score decreased by 1 for encountering a storm. Current Score: {score}"
        )
    elif event == 2:
        print_pause(
            "You stumble upon a hidden cache of supplies!"
        )
        score += 2
        print_pause(
            f"Score increased by 2 for finding supplies. Current Score: {score}"
        )
    elif event == 3:
        print_pause(
            "You discover an ancient map that may lead to treasure!"
        )
        score += 1
        print_pause(
            f"Score increased by 1 for finding a map. Current Score: {score}"
        )
    elif event == 4:
        print_pause(
            "Bandits attack your group, but you manage to scare them off."
        )
        score -= 1
        print_pause(
            f"Score decreased by 1 for encountering bandits. Current Score: {score}"
        )
    elif event == 5:
        print_pause(
            "You encounter a wise old man who offers guidance."
        )
        score += 1
        print_pause(
            f"Score increased by 1 for meeting the old man. Current Score: {score}"
        )
    elif event == 6:
        print_pause(
            "You find an abandoned campsite with leftover provisions."
        )
        score += 1
        print_pause(
            f"Score increased by 1 for finding provisions. Current Score: {score}"
        )
    elif event == 7:
        print_pause(
            "A mysterious mist envelops you, causing confusion."
        )
        score -= 1
        print_pause(
            f"Score decreased by 1 for encountering confusion. Current Score: {score}"
        )
    elif event == 8:
        print_pause(
            "You encounter a friendly local who shares valuable information."
        )
        score += 1
        print_pause(
            f"Score increased by 1 for meeting a local. Current Score: {score}"
        )
    elif event == 9:
        print_pause(
            "You find a hidden passage that leads deeper into the forest."
        )
        score += 1
        print_pause(
            f"Score increased by 1 for finding a hidden passage. Current Score: {score}"
        )
    else:
        print_pause(
            "You hear something in the woods, but it fades away."
        )
        print_pause("No change in score.")

    return score

def handle_village_road(score):
    """
    Function to handle events and choices on the village road.
    """
    print_pause(
        "You arrive at the village. You find clues leading to the mansion."
    )
    score += 2
    print_pause(
        f"Score increased by 2 for finding clues. Current Score: {score}"
    )

    print_pause(
        "While walking through the village, "
        "you encounter villagers and obstacles."
    )

    while True:
        print_pause(
            "What will you do?"
        )
        print_pause(
            "Press (1) to talk to the villagers."
        )
        print_pause(
            "Press (2) to investigate an old ruin nearby."
        )
        print_pause(
            "Press (3) to navigate around a broken bridge."
        )
        print_pause(
            "Press (4) to continue on the main road towards the mansion."
        )

        choice = input("Enter your choice (1-2-3-4): ").strip()

        if choice == "1":
            print_pause(
                "You decide to talk to the villagers."
            )
            print_pause(
                "The villagers share stories of "
                "a hidden shortcut through the mountains."
            )
            score += 1
            print_pause(
                f"Score increased by 1 for knowing essential information. Current Score: {score}"
            )
            break
        elif choice == "2":
            print_pause(
                "You investigate the old ruin nearby."
            )
            print_pause(
                "You find an ancient artifact that could be valuable!"
            )
            score += 2
            print_pause(
                f"Score increased by 2 for finding a valuable artifact. Current Score: {score}"
            )
            break
        elif choice == "3":
            print_pause(
                "You navigate around the broken bridge."
            )
            print_pause(
                "You slip and fall, losing some provisions."
            )
            score -= 1
            print_pause(
                f"Score decreased by 1 for losing provisions. Current Score: {score}"
            )
            break
        elif choice == "4":
            print_pause(
                "You continue on the main road towards the mansion."
            )
            print_pause(
                "As you continue your journey..."
            )
            score = handle_random_event(score)
            break
        else:
            print_pause(
                "Invalid input. Please enter a number from 1 to 4."
            )

    return score

def handle_dense_forest(score):
    """
    Function to handle events and choices in the dense forest.
    """
    print_pause(
        "You choose to venture into the dense forest. You are a brave man."
    )
    score += 1
    print_pause(
        f"Score increased by 1 for your courage. Current Score: {score}"
    )

    print_pause(
        "You enter the dense forest. "
        "It's dark with sounds of unknown creatures."
    )

    while True:
        print_pause(
            "What will you do?"
        )
        print_pause(
            "Press (1) to navigate through the forest cautiously."
        )
        print_pause(
            "Press (2) to climb a tall tree to get a better view."
        )

        choice = input("Enter your choice (1-2): ").strip()

        if choice == "1":
            print_pause(
                "You attempt to navigate through the forest cautiously."
            )
            print_pause(
                "You find a hidden path that leads deeper into the forest."
            )
            score += 1
            print_pause(
                f"Score increased by 1 for finding a hidden path. Current Score: {score}"
            )
            break
        elif choice == "2":
            print_pause(
                "You climb a tall tree to get a better view."
            )
            print_pause(
                "You attract the attention of a large predator "
                "and have to climb down quickly."
            )
            score -= 1
            print_pause(
                f"Score decreased by 1 for attracting attention. Current Score: {score}"
            )
            break
        else:
            print_pause(
                "Invalid input. Please enter 1 or 2."
            )

    print_pause(
        "As you journey deeper into the forest..."
    )
    score = handle_random_event(score)

    return score

def handle_mountain_shortcut(score):
    """
    Function to handle events and choices on the mountain shortcut.
    """
    print_pause(
        "You choose to take a risky shortcut through the mountains."
    )
    score -= 1
    print_pause(
        f"Score decreased by 1 for taking a risky shortcut. Current Score: {score}"
    )

    print_pause(
        "The shortcut is treacherous but saves time."
    )

    while True:
        print_pause(
            "What will you do?"
        )
        print_pause(
            "Press (1) to climb a steep cliff to bypass a dangerous stretch."
        )
        print_pause(
            "Press (2) to follow a narrow trail with overgrown vegetation."
        )

        choice = input("Enter your choice (1-2): ").strip()

        if choice == "1":
            print_pause(
                "You decide to climb a steep cliff."
            )
            print_pause(
                "You slip while climbing and lose some equipment."
            )
            score -= 1
            print_pause(
                f"Score decreased by 1 for losing some equipment. Current Score: {score}"
            )
            break
        elif choice == "2":
            print_pause(
                "You choose to follow a narrow trail with overgrown vegetation."
            )
            print_pause(
                "The trail leads you to a hidden cave with valuable resources!"
            )
            score += 2
            print_pause(
                f"Score increased by 2 for finding valuable resources. Current Score: {score}"
            )
            break
        else:
            print_pause(
                "Invalid input. Please enter 1 or 2."
            )

    print_pause(
        "As you navigate the treacherous mountains..."
    )
    score = handle_random_event(score)

    return score

def play_game():
    """
    Function to start and play the game.
    """
    score = 0

    print_pause(
        "Welcome to the mysterious adventure journey!"
    )
    print_pause(
        "You and your friends decided to go on a journey "
        "to find the mysterious treasure in an old mansion."
    )
    print_pause(
        "Oops! Suddenly the GPS has stopped and there are "
        "multiple paths in front of you. Choose one of them."
    )

    while True:
        print_pause(
            "Choose your path:"
        )
        print_pause(
            "Press (1) to travel through the village road."
        )
        print_pause(
            "Press (2) to venture into the dense forest."
        )
        print_pause(
            "Press (3) to take a risky shortcut through the mountains."
        )

        choice = input("Enter your choice (1-2-3): ").strip()

        if choice == "1":
            score = handle_village_road(score)
            break
        elif choice == "2":
            score = handle_dense_forest(score)
            break
        elif choice == "3":
            score = handle_mountain_shortcut(score)
            break
        else:
            print_pause(
                "Invalid choice. Please choose a number from 1 to 3."
            )

    # Check winning and losing conditions based on score
    if score >= 3:
        print_pause(
            "Congratulations! You have a high score "
            "and found the mysterious treasure."
        )
        print_pause(
            "You win!"
        )
    elif score <= 0:
        print_pause(
            "Oops! Your score is too low. You couldn't find the treasure."
        )
        print_pause(
            "You lose!"
        )
    else:
        print_pause(
            "You couldn't find the treasure this time."
        )
        print_pause(
            "You lose!"
        )

# Start the game
if __name__ == "__main__":
    while True:
        play_game()
        again = get_yes_no_choice("Do you want to play again? (yes/no): ")
        if again == "no":
            break