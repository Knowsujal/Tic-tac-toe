"""
Tic-Tac-Toe AI (Minimax with Alpha-Beta pruning)

Usage:
  - Save this file as tic_tac_toe_ai.py and run: python tic_tac_toe_ai.py
  - Choose whether to play X or O. X always goes first.
  - Enter moves as a number 1-9 corresponding to the board positions below:

    1 | 2 | 3
   ---+---+---
    4 | 5 | 6
   ---+---+---
    7 | 8 | 9

This implementation uses Minimax with alpha-beta pruning and is unbeatable when the AI plays optimally.

Features:
  - Human vs AI (choose symbol)
  - Clear board display and input validation
  - Optional: can be extended to GUI or web front-end

Author: ChatGPT (example project)
"""

from typing import List, Optional, Tuple
import math

Board = List[str]

WIN_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6)              # diagonals
]


def print_board(board: Board) -> None:
    def cell(i):
        return board[i] if board[i] != ' ' else str(i + 1)

    print(f" {cell(0)} | {cell(1)} | {cell(2)}")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)}")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)}")


def available_moves(board: Board) -> List[int]:
    return [i for i, v in enumerate(board) if v == ' ']


def check_winner(board: Board) -> Optional[str]:
    for a, b, c in WIN_COMBINATIONS:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return None


def is_full(board: Board) -> bool:
    return all(cell != ' ' for cell in board)


def evaluate(board: Board, ai_player: str, human_player: str) -> int:
    winner = check_winner(board)
    if winner == ai_player:
        return 10
    elif winner == human_player:
        return -10
    else:
        return 0


def minimax(board: Board, depth: int, is_maximizing: bool,
            alpha: int, beta: int, ai_player: str, human_player: str) -> Tuple[int, Optional[int]]:
    """Return (score, move). Score is evaluated for the AI player."""
    score = evaluate(board, ai_player, human_player)
    if score != 0 or is_full(board):
        # Terminal node
        return score, None

    if is_maximizing:
        best_score = -math.inf
        best_move = None
        for move in available_moves(board):
            board[move] = ai_player
            sc, _ = minimax(board, depth + 1, False, alpha, beta, ai_player, human_player)
            board[move] = ' '
            if sc > best_score:
                best_score = sc
                best_move = move
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break  # beta cut-off
        # Prefer quicker wins: subtract depth
        return best_score - depth, best_move
    else:
        best_score = math.inf
        best_move = None
        for move in available_moves(board):
            board[move] = human_player
            sc, _ = minimax(board, depth + 1, True, alpha, beta, ai_player, human_player)
            board[move] = ' '
            if sc < best_score:
                best_score = sc
                best_move = move
            beta = min(beta, best_score)
            if beta <= alpha:
                break  # alpha cut-off
        # Prefer the human to take longer to win: add depth
        return best_score + depth, best_move


def best_move(board: Board, ai_player: str, human_player: str) -> int:
    _, move = minimax(board, 0, True, -math.inf, math.inf, ai_player, human_player)
    # Fallback (shouldn't happen): take first available
    return move if move is not None else (available_moves(board)[0])


def human_turn(board: Board, human_player: str) -> None:
    while True:
        try:
            choice = input(f"Your move ({human_player}) — choose position 1-9: ")
            pos = int(choice.strip()) - 1
            if pos < 0 or pos > 8:
                print("Invalid position. Choose 1-9.")
                continue
            if board[pos] != ' ':
                print("Cell already taken. Pick another.")
                continue
            board[pos] = human_player
            break
        except ValueError:
            print("Please enter a number from 1 to 9.")


def play_game() -> None:
    board: Board = [' '] * 9

    print("Welcome to Tic-Tac-Toe (Human vs AI)")
    human_player = ''
    while human_player not in ('X', 'O'):
        human_player = input("Choose your symbol (X goes first): X or O: ").upper().strip()
    ai_player = 'O' if human_player == 'X' else 'X'

    current_player = 'X'  # X always starts

    print("Positions are numbered:")
    print_board([str(i+1) for i in range(9)])
    print()

    while True:
        print_board(board)
        winner = check_winner(board)
        if winner or is_full(board):
            break

        if current_player == human_player:
            human_turn(board, human_player)
        else:
            print(f"AI ({ai_player}) is thinking...")
            move = best_move(board, ai_player, human_player)
            board[move] = ai_player
            print(f"AI played at position {move + 1}")

        current_player = 'O' if current_player == 'X' else 'X'
        print()

    print_board(board)
    winner = check_winner(board)
    if winner == human_player:
        print("You win! Congratulations 🎉")
    elif winner == ai_player:
        print("AI wins. Better luck next time!")
    else:
        print("It's a tie (draw). Perfect play!")


if __name__ == '__main__':
    play_game()
