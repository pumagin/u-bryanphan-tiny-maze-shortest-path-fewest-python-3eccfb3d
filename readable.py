# Readable version of main.py: fewest 4-direction steps from S to E
# in each maze ('#' is a wall), or -1 when E cannot be reached.
import os


def solve(rows, cols):
    # Rows joined by '#', padded with wall rows: stride cols + 1, so
    # any step off the grid lands on '#'; no bounds check needed.
    width = cols + 1
    wall = "#" * width
    grid = wall + "#".join(rows) + wall
    goal = grid.index("E")
    # Breadth-first search, one frontier (one step) at a time.
    frontier = {grid.index("S")}
    seen = set(frontier)
    steps = 0
    while frontier and goal not in frontier:
        frontier = {n for c in frontier
                    for n in (c + 1, c - 1, c + width, c - width)
                    if grid[n] != "#"} - seen
        seen |= frontier
        steps += 1
    return steps if goal in frontier else -1


in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]  # the only input file, "<id>.in"
tokens = iter(open(os.path.join(in_dir, name)).read().split())
answers = []
for _ in range(int(next(tokens))):
    rows = int(next(tokens))
    cols = int(next(tokens))
    maze = [next(tokens) for _ in range(rows)]
    answers.append(str(solve(maze, cols)))
with open(os.path.join(out_dir, name[:-2] + "out"), "w") as f:
    f.write("\n".join(answers) + "\n")
