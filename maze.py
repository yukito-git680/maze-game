# 迷路のデータと表示
# "#" = 壁, " " = 通路, "S" = スタート, "G" = ゴール

import random

# ステージごとの迷路（上から順に遊ぶ）
MAZES = [
    # ステージ1
    [
        "##########",
        "#S   #   #",
        "# ## # # #",
        "#  #   # #",
        "## ##### #",
        "#      # #",
        "# #### # #",
        "#    #  G#",
        "##########",
    ],
    # ステージ2
    [
        "############",
        "#S #       #",
        "#  # ##### #",
        "# ##     # #",
        "#    ### # #",
        "#### #   # #",
        "#    # ### #",
        "# #### #   #",
        "#      # #G#",
        "############",
    ],
    # ステージ3
    [
        "##############",
        "#S     #     #",
        "# #### # ### #",
        "# #    #   # #",
        "# # ###### # #",
        "# #      # # #",
        "# ###### # # #",
        "#      # #   #",
        "###### # #####",
        "#      #    G#",
        "##############",
    ],
]


def generate(width, height, seed=None):
    """width×height の迷路を自動で作る（穴掘り法）。
    width と height は奇数にする（偶数なら1増やす）。
    スタートは左上、ゴールは右下。seed を渡すと毎回同じ迷路になる"""
    if width % 2 == 0:
        width += 1
    if height % 2 == 0:
        height += 1
    rng = random.Random(seed)

    # 最初は全部壁
    grid = [["#"] * width for _ in range(height)]

    # (1, 1) から掘り始め、行き止まりになったら戻って別の道を掘る
    grid[1][1] = " "
    stack = [(1, 1)]
    while stack:
        x, y = stack[-1]
        # 2マス先がまだ壁（未訪問）の方向を集める
        candidates = []
        for dx, dy in ((0, -2), (0, 2), (-2, 0), (2, 0)):
            nx, ny = x + dx, y + dy
            if 0 < nx < width - 1 and 0 < ny < height - 1 and grid[ny][nx] == "#":
                candidates.append((nx, ny))
        if candidates:
            nx, ny = rng.choice(candidates)
            grid[(y + ny) // 2][(x + nx) // 2] = " "  # 間の壁を壊す
            grid[ny][nx] = " "
            stack.append((nx, ny))
        else:
            stack.pop()

    grid[1][1] = "S"
    grid[height - 2][width - 2] = "G"
    return ["".join(row) for row in grid]


def find(maze, mark):
    """迷路の中から mark（"S" や "G"）の位置を (x, y) で返す"""
    for y, row in enumerate(maze):
        x = row.find(mark)
        if x != -1:
            return x, y
    return None


def is_wall(maze, x, y):
    """(x, y) が壁かどうか"""
    return maze[y][x] == "#"


def show(maze, player=None):
    """迷路を画面に表示する。player=(x, y) を渡すとその位置に "@" を表示"""
    for y, row in enumerate(maze):
        if player is not None and player[1] == y:
            x = player[0]
            row = row[:x] + "@" + row[x + 1:]
        print(row)


if __name__ == "__main__":
    for i, m in enumerate(MAZES, 1):
        print(f"ステージ{i}")
        show(m)
        print("スタート:", find(m, "S"), "ゴール:", find(m, "G"))
    print("自動生成の例")
    show(generate(15, 11))
