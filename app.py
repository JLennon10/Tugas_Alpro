from flask import Flask, render_template, jsonify

app = Flask(__name__)
steps = []

def is_safe(board, row, col, n):
    for i in range(col):
        if board[row][i] == 1: return False
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1: return False
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1: return False
    return True

def solve(board, col, n):
    if col >= n: return True
    for i in range(n):
        steps.append({'board': [row[:] for row in board], 'row': i, 'col': col, 'status': 'checking', 'msg': f"Memeriksa sel ({i}, {col})"})
        if is_safe(board, i, col, n):
            board[i][col] = 1
            steps.append({'board': [row[:] for row in board], 'row': i, 'col': col, 'status': 'safe', 'msg': f"Ratu aman di ({i}, {col})"})
            if solve(board, col + 1, n): return True
            board[i][col] = 0
            steps.append({'board': [row[:] for row in board], 'row': i, 'col': col, 'status': 'backtrack', 'msg': f"Buntu! Backtrack dari ({i}, {col})"})
        else:
            steps.append({'board': [row[:] for row in board], 'row': i, 'col': col, 'status': 'eliminated', 'msg': f"Eliminasi: ({i}, {col}) terancam"})
    return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/solve/<int:n>')
def get_solve(n):
    global steps
    steps = []
    board = [[0 for _ in range(n)] for _ in range(n)]
    solve(board, 0, n)
    return jsonify(steps)

if __name__ == '__main__':
    app.run(debug=True)
