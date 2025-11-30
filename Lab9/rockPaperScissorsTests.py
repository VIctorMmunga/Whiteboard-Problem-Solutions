
from rockPaperScissors import generateComputerMove, determineWinner, playRound

def test_generateComputerMove():
    for _ in range(10):
        move = generateComputerMove()
        assert move in ["Rock", "Paper", "Scissors"]
def test_determineWinner():
    assert determineWinner("Rock", "Paper") == "Paper"
    assert determineWinner("Rock", "Scissors") == "Rock"
    assert determineWinner("Paper", "Scissors") == "Scissors"
    assert determineWinner("Paper", "Rock") == "Paper"
    assert determineWinner("Scissors", "Rock") == "Rock"
    assert determineWinner("Scissors", "Paper") == "Scissors"
    assert determineWinner("Rock", "Rock") == "Draw"
    assert determineWinner("Paper", "Paper") == "Draw"
    assert determineWinner("Scissors", "Scissors") == "Draw"
def fixed_computer_move():
    return "Rock"
def test_playRound(monkeypatch):
    monkeypatch.setattr('rockPaperScissors.generateComputerMove', fixed_computer_move)
    assert playRound("Paper") == "Human Wins!"
    assert playRound("Rock") == "Draw"
    assert playRound("Scissors") == "Computer Wins!"