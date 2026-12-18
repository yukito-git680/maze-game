# 迷路のデータと表示
# "#" = 壁, " " = 通路, "S" = スタート, "G" = ゴール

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
