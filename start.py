import maze
from character import Character

print("迷路ゲーム")
input("Enterキーでスタート")

player = Character()
while True:
    maze.show((player.x, player.y))
    print(f"歩数: {player.steps}")
    key = input("w/a/s/d で移動（q で終了）: ").strip().lower()
    if key == "q":
        print("ゲームを終了します")
        break
    if not player.move(key):
        print("そこには進めません")
    if player.is_goal():
        maze.show((player.x, player.y))
        print(f"ゴール！クリアおめでとう！（{player.steps}歩）")
        break
