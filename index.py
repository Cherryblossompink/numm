import random

# Function
def guess_game():
    number = random.randint(20, 30)

    guess = int(input("20から30の間の数字を予想してください。  "))

    if guess == number:
        print("正解です！！✅")
    else:
        print("❌それは間違いです！その番号は", number)

# Start game
guess_game()
