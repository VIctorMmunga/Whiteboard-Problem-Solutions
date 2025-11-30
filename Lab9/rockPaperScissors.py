import random

def generateComputerMove():
    return random.choice(["Rock", "Paper", "Scissors"])
def determineWinner(move1, move2):
    if move1 == move2:
        return "Draw"
    rules = {
        "Rock": "Scissors",
        "Paper": "Rock",
        "Scissors": "Paper"
    }
    if rules[move1] == move2:
        return move1
    else:
        return move2
def playRound(humanMove):
    computerMove = generateComputerMove()
    winner = determineWinner(humanMove, computerMove)
    if winner == "Draw":
        return "Draw"
    elif winner == humanMove:
        return "Human Wins!"
    else:
        return "Computer Wins!"
def main():
    print("Welcome to Rock Paper Scissors!")
    rounds = int(input("Enter an odd number of rounds to play: "))
    if rounds % 2 == 0:
        print("Please enter an odd number of rounds.")
        return
    humanWins = 0
    computerWins = 0
    for i in range(rounds):
        humanMove = input("Enter your move (Rock, Paper, Scissors): ").capitalize()
        result = playRound(humanMove)
        print(f"Round {i+1}: {result}")
        if result == "Human Wins!":
            humanWins += 1
        elif result == "Computer Wins!":
            computerWins += 1
        if humanWins > rounds // 2:
            print("Human wins the game!")
            break
        elif computerWins > rounds // 2:
            print("Computer wins the game!")
            break
if __name__ == "__main__":
    main()