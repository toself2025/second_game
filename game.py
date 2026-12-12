import turtle
import subprocess

# 调用你的 C++ 程序，比如让它算 5 + 3
result = subprocess.run(["./calc", "5", "3"], capture_output=True, text=True)
print("C++ 算出来的结果是：", result.stdout)
# 创建屏幕
screen = turtle.Screen()
screen.title("我的 2D 游戏")

# 创建玩家（小海龟）
player = turtle.Turtle()
player.shape("square") # 变成正方形
player.color("blue")

# 移动函数
def move_up(): player.forward(20)
def move_down(): player.backward(20)

# 绑定键盘按键
screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")

screen.mainloop()
