"""64-Maze Blitz: BFS shortest path from S to E, -1 when unreachable."""
import sys, os, glob
from collections import deque


def solve(data):
    lines = data.splitlines()
    if not lines:
        return ""
    t = int(lines[0])
    i = 1
    out = []
    for _ in range(t):
        R, C = map(int, lines[i].split())
        i += 1
        grid = lines[i:i + R]
        i += R
        flat = "".join(grid)
        start = flat.find("S")
        goal = flat.find("E")
        dist = [-1] * (R * C)
        dist[start] = 0
        q = deque([start])
        while q:
            x = q.popleft()
            if x == goal:
                break
            d = dist[x] + 1
            col = x % C
            neighbours = (x - C, x + C,
                          x - 1 if col else -1,
                          x + 1 if col < C - 1 else -1)
            for y in neighbours:
                if 0 <= y < R * C and dist[y] < 0 and flat[y] != "#":
                    dist[y] = d
                    q.append(y)
        out.append(str(dist[goal]))
    return "\n".join(out) + "\n"


def main():
    ins = sorted(glob.glob("/input/*.in"))
    if ins:
        os.makedirs("/output", exist_ok=True)
        for p in ins:
            o = "/output/" + os.path.basename(p)[:-3] + ".out"
            with open(p) as f:
                result = solve(f.read())
            with open(o, "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
