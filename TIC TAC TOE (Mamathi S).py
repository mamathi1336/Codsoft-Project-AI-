import math
import random

def print_board(b):
    print()
    for i in range(0, 9, 3):
        print(f" {b[i]} | {b[i+1]} | {b[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()

def print_guide():
    g = [str(i+1) for i in range(9)]
    print("\nMove guide (positions 1–9):")
    for i in range(0, 9, 3):
        print(f" {g[i]} | {g[i+1]} | {g[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in wins:
        if b[a] == b[c] == b[d] and b[a] != ' ':
            return b[a]
    if ' ' not in b:
        return 'Draw'
    return None

def available_moves(b):
    return [i for i,v in enumerate(b) if v == ' ']

def minimax(b, depth, alpha, beta, maximizing, ai, human):
    winner = check_winner(b)
    if winner == ai:
        return 10 - depth, None
    if winner == human:
        return depth - 10, None
    if winner == 'Draw':
        return 0, None
    if maximizing:
        max_eval, best_move = -math.inf, None
        for m in available_moves(b):
            b[m] = ai
            score, _ = minimax(b, depth+1, alpha, beta, False, ai, human)
            b[m] = ' '
            if score > max_eval:
                max_eval, best_move = score, m
            alpha = max(alpha, score)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval, best_move = math.inf, None
        for m in available_moves(b):
            b[m] = human
            score, _ = minimax(b, depth+1, alpha, beta, True, ai, human)
            b[m] = ' '
            if score < min_eval:
                min_eval, best_move = score, m
            beta = min(beta, score)
            if beta <= alpha:
                break
        return min_eval, best_move

def ai_move(b, ai, human):
    _, move = minimax(b, 0, -math.inf, math.inf, True, ai, human)
    if move is None:
        move = random.choice(available_moves(b))
    b[move] = ai
    print(f"AI chose position {move+1}")

def human_move(b, human):
    moves = available_moves(b)
    while True:
        try:
            choice = input("Enter your move (1-9): ").strip()
            if choice.lower() in ('q','quit','exit'):
                print("Game exited.")
                exit()
            pos = int(choice) - 1
            if pos in moves:
                b[pos] = human
                return
            print("Invalid move. Try again.")
        except:
            print("Invalid input. Enter a number 1-9 or 'q' to quit.")

def choose_symbol():
    while True:
        c = input("Choose your symbol (X/O): ").strip().upper()
        if c in ('X','O'):
            return c
        print("Invalid choice. Choose X or O.")

def choose_first():
    while True:
        c = input("Who goes first? (me/ai/random): ").strip().lower()
        if c in ('me','ai','random'):
            return c
        print("Type 'me', 'ai', or 'random'.")

def main():
    print("Welcome to Tic-Tac-Toe AI!")
    print_guide()
    board = [' ']*9
    human = choose_symbol()
    ai = 'O' if human == 'X' else 'X'
    first = choose_first()
    turn = random.choice(['me','ai']) if first=='random' else first
    print(f"You are {human}. AI is {ai}. {turn.capitalize()} goes first.")

    while True:
        print_board(board)
        state = check_winner(board)
        if state:
            if state == 'Draw':
                print("It's a draw!")
            else:
                print(f"{state} wins!")
            break
        if turn == 'me':
            human_move(board, human)
            turn = 'ai'
        else:
            print("AI is thinking...")
            ai_move(board, ai, human)
            turn = 'me'

if __name__ == "__main__":
    main()
