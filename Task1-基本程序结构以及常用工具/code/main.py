import random

def generate_answer(min_num,max_num):
    return random.randint(min_num,max_num)

def judge_guess(guess,answer):
    if guess > answer:
        return"太大了","↑"
    elif guess < answer:
        return"太小了","↓"
    else:
        return"猜对了！","✓"

def play_game():
    print("=====全新一局猜数字游戏=====\n")

    while True:
        try:
            max_chance = int(input("请设置本局最大重试次数："))
            min_range = int(input("请设定数字最小值："))
            max_range = int(input("请设定数字最大值："))
            if min_range >= max_range or max_chance <=0:
                print("输入不合法！范围最小值要小于最大值，次数必须大于0")
                continue
            break
        except ValueError:
            print("请输入有效的纯数字！")

    answer = generate_answer(min_range,max_range)
    remain_times = max_chance
    history = []
    is_win = False  #标记玩家有没有赢，初始默认未获胜

    print(f"\n游戏开始！数字范围{min_range}~{max_range},你共有{max_chance}次机会！\n")
    while remain_times > 0:
        print(f"\n剩余尝试次数：{remain_times}")
        input_str = input(f"请输入你猜的数字({min_range}-{max_range}):")
        if not input_str.isdigit():
            print("请输入整数数字，不要输入字母/符号！")
            continue

        guess_num = int(input_str)
        remain_times -= 1

        tip,symbol = judge_guess(guess_num,answer)
        history.append(f"{guess_num} {symbol}")

        if tip == "太大了":
            print("提示：太大了，请重新输入！")
        elif tip == "太小了":
            print("提示：太小了，请重新输入！")
        else:
            total_try = max_chance-remain_times
            print(f"恭喜你猜对了！总共尝试了{total_try}次")
            is_win = True   #反馈玩家获胜
            break
    if not is_win:
        print(f"\n游戏结束，重试次数已用完！正确答案是：{answer}\n")
    print("\n你的完整猜测轨迹：\n")
    print("——".join(history))

def main():
    while True:
        play_game()
        again = input("\n是否重新开始新游戏？（输入y继续，其他任意退出）：").lower()
        if again == "y":
            print("游戏已退出，欢迎下次再来！")
            break

if __name__ == "__main__":
    main()