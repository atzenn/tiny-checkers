import sys
sys.path.insert(0, '/tmp/s3')
from main import legal_moves, best_move

# (a) Standard opening: black on 0..11, white on 20..31, black to move
board = [1]*12 + [0]*8 + [3]*12
ply = 0

moves = legal_moves(board, 1, ply)
print("Legal moves:", sorted(moves))

expected = [(8,12),(9,13),(9,12),(10,14),(10,13),(11,15),(11,14)]
print("Expected:  ", sorted(expected))

# (b) Exactly these 7 moves
assert sorted(moves) == sorted(expected), f"MISMATCH: got {sorted(moves)}"
print("(b) PASS: exactly the 7 expected moves")

# (c) Deterministic: best_move twice, same result
m1 = best_move(board, 1, ply)
m2 = best_move(board, 1, ply)
print("best_move run 1:", m1)
print("best_move run 2:", m2)
assert m1 == m2, f"NOT DETERMINISTIC: {m1} != {m2}"
print("(c) PASS: deterministic")

# (d) File size under 4096
size = len(open('/tmp/s3/main.py','rb').read())
print("File size:", size, "bytes")
assert size < 4096, f"File too big: {size}"
print("(d) PASS: under 4096 bytes")

print("\nALL TESTS PASSED")
