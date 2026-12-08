VALID = ["rock", "paper", "scissors"]
# valid_en = ["sang", "kaghaz", "gheichi"]
# valid_fa = ["سنگ", "کاغذ", "قیچی"]

user1_win = 0
user2_win = 0

n = int(input("how many matches: "))

i = n


while i > 0:
    print(f"round {n - i + 1}: ")
    user1 = input(f"user1 enter your choice ({VALID[0]} / {VALID[1]} / {VALID[2]}) : ").lower()
    user2 = input(f"user2 enter your choice ({VALID[0]} / {VALID[1]} / {VALID[2]}) : ").lower()
    if user1 in VALID:
        if user2 in VALID:
            if user1 == user2:
                print(f"user1 : {user1} \nuser2: {user2} \ndraw")
            elif (user1 == VALID[0] and user2 == VALID[2]) or (user1 == VALID[1] and user2 == VALID[0]) or (user1 == VALID[2] and user2 == VALID[1]):
                print(f"user1 : {user1} \nuser2: {user2} \nuser1 wins")
                user1_win += 1
            else:
                print(f"user1 : {user1} \nuser2: {user2} \nuser2 wins")
                user2_win += 1
            i -= 1
        else:
            print("user2 enter valid choice")
    else:
        print("user1 enter valid choice")

print(f"user1 : {user1_win} wins\nuser2 : {user2_win} wins\ndraw : {n - (user1_win + user2_win)}")

if user1_win > user2_win:
    print("user1 win the game")
elif user2_win > user1_win:
    print("user2 win the game")
else:
    print("game draw")