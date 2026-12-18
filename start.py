import maze
from character import Character


def play_stage(number, stage_maze):
    """1ステージ遊ぶ。クリアしたら歩数を、途中でやめたら None を返す"""
    print(f"\n=== ステージ{number} ===")
    player = Character(stage_maze)
    while True:
        maze.show(stage_maze, (player.x, player.y))
        print(f"歩数: {player.steps}")
        key = input("w/a/s/d で移動（q で終了）: ").strip().lower()
        if key == "q":
            return None
        if not player.move(key):
            print("そこには進めません")
        if player.is_goal():
            maze.show(stage_maze, (player.x, player.y))
            print(f"ステージ{number} クリア！（{player.steps}歩）")
            return player.steps


# ランダムモードで作る迷路の大きさ（幅, 高さ）。だんだん大きくなる
RANDOM_SIZES = [(11, 9), (15, 11), (21, 13)]

print("迷路ゲーム")
input("Enterキーでスタート")

mode = ""
while mode not in ("1", "2"):
    mode = input("1: ステージモード  2: ランダム迷路モード  どちらにしますか？: ").strip()

if mode == "1":
    stages = maze.MAZES
else:
    stages = [maze.generate(w, h) for w, h in RANDOM_SIZES]

total = 0
for number, stage_maze in enumerate(stages, 1):
    steps = play_stage(number, stage_maze)
    if steps is None:
        print("ゲームを終了します")
        break
    total += steps
else:
    print(f"\n全ステージクリア！おめでとう！（合計 {total}歩）")
