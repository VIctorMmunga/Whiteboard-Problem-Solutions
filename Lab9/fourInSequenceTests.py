 
# Victor Mmunga
# Tests for fourInSequence.py functions
import pytest
import random
from fourInSequence import checkForNextMoveWin, checkAdjacent, checkDraw, checkWinner, getPlayerPiece, createBoard, dropPieceIntoBoard

def test_checkDraw():
    board = createBoard(7, 6)
    assert checkDraw(board) == False
    for row in range(6):
        for col in range(7):
            board[row][col] = getPlayerPiece(1)
    assert checkDraw(board) == True
def test_checkWinner_horizontal():
    board = createBoard(7, 6)
    for c in range(4):
        dropPieceIntoBoard(board, c, 1)
    assert checkWinner(board, 1) == True
    assert checkWinner(board, 2) == False
def test_checkWinner_vertical():
    board = createBoard(7, 6)
    col = 0
    for _ in range(4):
        dropPieceIntoBoard(board, col, 2)
    assert checkWinner(board, 2) == True
    assert checkWinner(board, 1) == False
def test_checkWinner_diagonal():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 0, 1)
    dropPieceIntoBoard(board, 1, 2)
    dropPieceIntoBoard(board, 1, 1)
    dropPieceIntoBoard(board, 2, 2)
    dropPieceIntoBoard(board, 2, 2)
    dropPieceIntoBoard(board, 2, 1)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 1)
    assert checkWinner(board, 1) == True
def test_checkForNextMoveWin_horizontal():
    board = createBoard(7, 6)
    for c in range(3):
        dropPieceIntoBoard(board, c, 1)
    assert checkForNextMoveWin(board, 1) == 3
def test_checkAdjacent_basic():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 0, 1)
    col = checkAdjacent(board, 1)
    assert col in [0, 1]