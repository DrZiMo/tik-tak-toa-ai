import random
from tkinter import *

# ---------- AI Logic ----------
difficulty = "Normal"  # default difficulty
ai_score = 0
last_ai_move = None


def minimax(board, is_ai):
    """
    Minimax function for Hard mode.
    is_ai = True if it's AI's turn, False if player's turn
    Returns a tuple: (best_score, best_move)
    """
    winner = check_winner_sim(board)
    if winner == 'O':  # AI wins
        return 1, None
    elif winner == 'X':  # Player wins
        return -1, None
    elif all(cell != '' for row in board for cell in row):  # Tie
        return 0, None

    empty_positions = [(r, c) for r in range(3)
                       for c in range(3) if board[r][c] == '']

    if is_ai:
        best_score = -float('inf')
        best_move = None
        for r, c in empty_positions:
            board[r][c] = 'O'
            score, _ = minimax(board, False)
            board[r][c] = ''
            if score > best_score:
                best_score = score
                best_move = (r, c)
        return best_score, best_move
    else:
        best_score = float('inf')
        best_move = None
        for r, c in empty_positions:
            board[r][c] = 'X'
            score, _ = minimax(board, True)
            board[r][c] = ''
            if score < best_score:
                best_score = score
                best_move = (r, c)
        return best_score, best_move


def ai_choose_move():
    empty_positions = [(r, c) for r in range(3)
                       for c in range(3) if buttons[r][c]['text'] == '']
    if not empty_positions:
        return None

    # Easy: random move
    if difficulty == "Easy":
        return random.choice(empty_positions)

    # Hard: Minimax
    if difficulty == "Hard":
        board = [[buttons[r][c]['text'] for c in range(3)] for r in range(3)]
        _, move = minimax(board, True)
        return move

    # Normal: pick random best scoring (from previous ai_scores)
    best_score = -float('inf')
    best_moves = []
    for r, c in empty_positions:
        pos = r*3 + c
        score = ai_scores.get(pos, 0)
        if score > best_score:
            best_score = score
            best_moves = [(r, c)]
        elif score == best_score:
            best_moves.append((r, c))
    return random.choice(best_moves)


def ai_move():
    move = ai_choose_move()
    if move is not None:
        r, c = move
        next_turn(r, c)
        return r*3 + c
    return None

# ---------- Board Simulation for Minimax ----------


def check_winner_sim(board):
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] != '':
            return board[row][0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != '':
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] != '':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '':
        return board[0][2]
    return None


# ---------- Game Logic ----------
ai_scores = {i: 0 for i in range(9)}


def update_ai_score(move, result):
    if move is not None:
        ai_scores[move] += result


def next_turn(row, col):
    global player, last_ai_move, ai_score

    if buttons[row][col]['text'] == '' and check_winner() == False:
        buttons[row][col]['text'] = player
        winner = check_winner()

        if winner == False:
            player = 'O' if player == 'X' else 'X'
            label.config(text=player + ' turn')

            if player == 'O':
                last_ai_move = ai_move()

        elif winner == True:
            label.config(text=player + ' wins')
            if player == 'O':
                ai_score += 1
            else:
                ai_score -= 1
            ai_label.config(text=f'AI points: {ai_score}')

        elif winner == "Tie":
            label.config(text='Tie')


def new_game():
    global player
    player = 'X'
    label.config(text=player + ' turn')
    for row in range(3):
        for col in range(3):
            buttons[row][col].config(text='', bg='#F0F0F0')


def empty_space():
    spaces = 9
    for row in range(3):
        for col in range(3):
            if buttons[row][col]['text'] != '':
                spaces -= 1
    spaces_label.config(text='spaces: ' + str(spaces))
    return spaces > 0


def check_winner():
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != '':
            buttons[row][0].config(bg=winner_color)
            buttons[row][1].config(bg=winner_color)
            buttons[row][2].config(bg=winner_color)
            return True
    for col in range(3):
        if buttons[0][col]['text'] == buttons[1][col]['text'] == buttons[2][col]['text'] != '':
            buttons[0][col].config(bg=winner_color)
            buttons[1][col].config(bg=winner_color)
            buttons[2][col].config(bg=winner_color)
            return True
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != '':
        buttons[0][0].config(bg=winner_color)
        buttons[1][1].config(bg=winner_color)
        buttons[2][2].config(bg=winner_color)
        return True
    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != '':
        buttons[0][2].config(bg=winner_color)
        buttons[1][1].config(bg=winner_color)
        buttons[2][0].config(bg=winner_color)
        return True
    elif not empty_space():
        for row in range(3):
            for col in range(3):
                buttons[row][col].config(bg=tie_color)
        return "Tie"
    else:
        return False


# ---------- GUI Setup ----------
winner_color = 'green'
tie_color = 'yellow'

window = Tk()
window.title('Tic-Tac-Toe Minimax AI')

players = ['X', 'O']
player = 'X'

buttons = [[0]*3 for _ in range(3)]

label = Label(text=player + ' turn', font=(40))
label.pack(side='top', pady=5)

# Difficulty selection


def set_difficulty(level):
    global difficulty
    difficulty = level
    new_game()


diff_frame = Frame(window)
diff_frame.pack(pady=5)
Button(diff_frame, text='Easy', command=lambda: set_difficulty(
    'Easy')).pack(side='left', padx=5)
Button(diff_frame, text='Normal', command=lambda: set_difficulty(
    'Normal')).pack(side='left', padx=5)
Button(diff_frame, text='Hard', command=lambda: set_difficulty(
    'Hard')).pack(side='left', padx=5)

# Info frame
info_frame = Frame(window)
info_frame.pack(side='top', fill='x', pady=5)
spaces_label = Label(info_frame, text='spaces: 9', padx=2)
spaces_label.pack(side='left')
ai_label = Label(info_frame, text='AI points: 0', padx=2)
ai_label.pack(side='right')

reset_button = Button(text='restart', command=new_game,
                      background="#4AEA4A", width=10, font=('', 10))
reset_button.pack(side='bottom', padx=5, pady=5)

frame = Frame(window)
frame.pack()
for row in range(3):
    for col in range(3):
        buttons[row][col] = Button(frame, text='', font=(
            '', 20), width=5, height=2, highlightthickness=0, bd=1, relief='solid',
            command=lambda r=row, c=col: next_turn(r, c))
        buttons[row][col].grid(row=row, column=col)

window.mainloop()
