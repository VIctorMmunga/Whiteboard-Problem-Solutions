# Victor
# Started: 2025-11-25
# Assignment: Candy Realm (candyRealm.py)
#
# Simple, beginner-friendly Python version of a Candy Land style game.
# - Run this script in a terminal/console.
# - Choose human and computer players (total 4 players).
# - Choose how many copies of each color card to put in the deck.
# - There is a simple visual board printed to the console and you see moves.
# - Program protects against bad input (won't crash if you type letters).
#
# Notes for teacher / student:
# - This is small, clear code aimed for learning. Change things freely!
# - To play again after a game ends, you'll return to the main menu.

import random
import sys

# ----------------------------
# Configuration (easy to change)
# ----------------------------
BOARD_TILES = [
    "M","R","B","M","C","G","B","Y","C","B","G","Y","G","C","Y","R","M","R"
]
# You can change the tiles above to design a different board.
# The last element is the GOAL tile. A player wins by reaching index len(BOARD_TILES)-1.

COLOR_NAMES = {
    "M": "Magenta",
    "R": "Red",
    "B": "Blue",
    "G": "Green",
    "Y": "Yellow",
    "C": "Cyan"
}

# ----------------------------
# Utilities for safe input
# ----------------------------

def safe_int(prompt, min_val=None, max_val=None):
    """Ask for an int; keep asking until the user gives a valid integer in range."""
    while True:
        try:
            s = input(prompt).strip()
            val = int(s)
            if (min_val is not None and val < min_val) or (max_val is not None and val > max_val):
                print(f"Please enter a number between {min_val} and {max_val}.")
                continue
            return val
        except ValueError:
            print("That's not a number. Try again.")

def safe_choice(prompt, choices):
    """Ask for a choice string from choices (list). Keep asking until valid."""
    choices_lower = [c.lower() for c in choices]
    while True:
        s = input(prompt).strip().lower()
        if s in choices_lower:
            return s
        print("Invalid choice. Try again.")

# ----------------------------
# Deck (cards) functions
# ----------------------------

def make_deck(copies_per_color):
    """
    Build a deck from the board colors.
    copies_per_color: how many copies of each color letter to include.
    Returns a list of card color letters shuffled.
    """
    colors = sorted(set(BOARD_TILES))  # unique colors used on board
    deck = []
    for color in colors:
        deck += [color] * copies_per_color
    random.shuffle(deck)
    return deck

def draw_card(deck, discard):
    """
    Draw the top card from deck.
    If deck empty, reshuffle discard into deck.
    Returns (card, deck, discard)
    """
    if not deck:
        if not discard:
            # No cards at all; shouldn't happen because we create deck at start,
            # but just in case, rebuild a fresh deck with 1 copy.
            deck = make_deck(1)
            print("Rebuilding deck with 1 copy of each color.")
        else:
            deck = discard[:]
            discard.clear()
            random.shuffle(deck)
            print("Deck was empty. Reshuffled the discard pile into the deck.")
    card = deck.pop(0)  # draw from top (front)
    discard.append(card)
    return card, deck, discard

def shuffle_deck(deck, discard):
    """Shuffle deck and discard together and return new deck and empty discard."""
    combined = deck + discard
    random.shuffle(combined)
    return combined, []

# ----------------------------
# Board printing
# ----------------------------

def print_board(player_positions, show_board_line=True):
    """
    Print a simple text board and player tokens.
    player_positions: list of indices where each player is located.
    """
    size = len(BOARD_TILES)
    # First print numbers on tiles (1-based index for readability)
    if show_board_line:
        tiles_line = " ".join(BOARD_TILES)
        print("\nBOARD:")
        print("TILES:", tiles_line)
    # Print player tokens under board: each tile shows players on it or '.' if empty.
    tokens = []
    for i in range(size):
        players_here = [str(pi+1) for pi,pos in enumerate(player_positions) if pos == i]
        if players_here:
            # join players, limit to 2 chars for clarity if many players on same tile
            token = "".join(players_here)
        else:
            token = "."
        tokens.append(token)
    print("PLAY: ", " ".join(tokens))
    print("Goal is tile", size, "(", BOARD_TILES[-1], ")")
    print()

# ----------------------------
# Movement rules
# ----------------------------

def move_player_by_card(current_pos, card):
    """
    Given player's current tile index and a color card,
    move the player to the next tile of that color after current_pos.
    If no such tile exists, move to goal (last tile).
    Returns new position and number of spaces advanced.
    """
    size = len(BOARD_TILES)
    # search from current_pos+1 to end for the color
    for idx in range(current_pos + 1, size):
        if BOARD_TILES[idx] == card:
            return idx, idx - current_pos
    # not found: go to goal
    goal = size - 1
    return goal, goal - current_pos

# ----------------------------
# AI behavior
# ----------------------------

def ai_choice(deck, discard):
    """
    Very simple AI:
    - If deck is short (<3) it shuffles 30% chance.
    - Otherwise 80% draw, 20% shuffle.
    Returns 'd' or 's'.
    """
    if len(deck) < 3:
        return 's' if random.random() < 0.3 else 'd'
    return 's' if random.random() < 0.2 else 'd'

# ----------------------------
# Game flow
# ----------------------------

def play_game():
    """Main routine to set up and play one game, then return to menu."""
    print("\n--- Start a new game: Candy Realm ---")
    # Ask players: how many human players?
    humans = safe_int("How many human players? [1-4]: ", 1, 4)
    total_players = 4 
    # Ask how many copies of each card
    copies = safe_int("How many copies of each card color? [1-5]: ", 1, 5)

    # Setup players list: each player is a dict with type 'HUMAN' or 'COMPUTER' and name.
    players = []
    for i in range(humans):
        default_name = f"Player {i+1}"
        name = input(f"Enter name for human player {i+1} (press Enter for '{default_name}'): ").strip()
        if not name:
            name = default_name
        players.append({'type': 'HUMAN', 'name': name})

    # fill remaining slots with computers
    for i in range(humans, total_players):
        players.append({'type': 'COMPUTER', 'name': f"Computer {i+1}"})

    # Create deck and discard pile
    deck = make_deck(copies)
    discard = []

    # Starting positions: before tile 0 -> index -1 means off board start.
    player_positions = [-1] * total_players

    # Game variables
    current_player = 0
    winner = None
    turns = 0

    # Print initial board and deck (show deck top 10 for transparency)
    print_board(player_positions)
    print_deck_snapshot(deck)

    # Main game loop
    while winner is None:
        turns += 1
        p = players[current_player]
        print(f"--- Turn {turns}: {p['name']} ({p['type']}) ---")
        # Show small board snapshot
        print_board(player_positions, show_board_line=False)
        # Player actions:
        if p['type'] == 'HUMAN':
            action = safe_choice(f"{p['name']}: [d]raw, [s]huffle deck, or [q]quit?: ", ['d','s','q'])
        else:
            action = ai_choice(deck, discard)
            print(f"{p['name']} (COMPUTER) chooses:", "draw" if action=='d' else "shuffle")

        if action == 'q':
            print("Quitting to main menu.")
            return  # exit to menu

        if action == 's':
            deck, discard = shuffle_deck(deck, discard)
            print(f"{p['name']} has shuffled the deck!")
            input("Press [ENTER] To Continue...")
            # next player's turn
            current_player = (current_player + 1) % total_players
            continue

        # draw a card
        card, deck, discard = draw_card(deck, discard)
        print(f"{p['name']} has drawn: {card} ({COLOR_NAMES.get(card, 'Unknown')})")

        # move player
        pos_before = player_positions[current_player]
        new_pos, advance = move_player_by_card(pos_before, card)
        player_positions[current_player] = new_pos

        if advance == 0:
            print(f"{p['name']} did not move.")
        else:
            print(f"{p['name']} moves forward {advance} space{'s' if advance != 1 else ''}!")

        # Check for winner
        if new_pos == len(BOARD_TILES) - 1:
            winner = current_player
            print_board(player_positions)
            print(f"*** {p['name']} WINS! ***")
            input("Press [ENTER] To Continue...")
            break

        input("Press [ENTER] To Continue...")
        # next player
        current_player = (current_player + 1) % total_players

    # End of game - return to menu
    print("Game over. Returning to main menu.\n")

def print_deck_snapshot(deck):
    """
    Print a short snapshot of the deck for players to see.
    Only prints first 30 cards to keep it readable.
    """
    if not deck:
        print("Deck is empty.")
        return
    snap = deck[:30]
    print("DECK (top...):", " ".join(snap))
    if len(deck) > len(snap):
        print(f"...and {len(deck) - len(snap)} more cards")
    print()

# ----------------------------
# Menu
# ----------------------------

def show_instructions():
    print("\nINSTRUCTIONS (short):")
    print("This is Candy Realm, like Candy Land.")
    print("On your turn you can draw the top card or shuffle the deck.")
    print("The drawn card is a color. You move to the next tile of that color.")
    print("First player to reach the last tile (goal) wins.")
    print("You may play with human or computer players (total 4 players).")
    print("If you enter a wrong input, the program will ask again instead of crashing.\n")
    input("Press [ENTER] to return to the main menu...")

def main_menu():
    print("Candy Realm!")
    print("By: Victor")
    print("[COM S 127 1]\n")
    while True:
        choice = safe_choice("MAIN MENU: [p]lay game, [i]nstructions, or [q]uit?: ", ['p','i','q'])
        if choice == 'p':
            play_game()
        elif choice == 'i':
            show_instructions()
        elif choice == 'q':
            print("Goodbye! Thanks for playing Candy Realm.")
            sys.exit(0)

# ----------------------------
# Run program
# ----------------------------
if __name__ == "__main__":
    main_menu()