# Modify Number Guessing Game
import random
winning_num = random.randint(1,100)
# winning_num = 43
guess = 1
guessed_num = int(input("Guess a number between 0 and 100: "))
game_over = False

while not game_over:
    # win
    if winning_num == guessed_num:
        print(f"You Win , you guessed it in {guess} times")
        game_over = True

    # guessed wrong
    else:
        if winning_num < guessed_num:
            print("Too high")
        else:
            print("Too low")
        guess += 1
        guessed_num = int(input("Guess again : "))

# OR
# while True:
#     # win
#     if winning_num == guessed_num:
#         print(f"You Win , you guessed it in {guess} times")
#         break

#     # guessed wrong
#     else:
#         if winning_num < guessed_num:
#             print("Too high")
#         else:
#             print("Too low")
#         guess += 1
#         guessed_num = int(input("Guess again : "))



# OR

# while not game_over:
#     guessed_num = int(input("Guess a number between 0 and 100: "))
#     # win
#     if winning_num == guessed_num:
#         print(f"You Win , you guessed it in {guess} times")
#         game_over = True

#     # guessed wrong
#     else:
#         if winning_num < guessed_num:
#             print("Too high")
#         else:
#             print("Too low")
#         guess += 1
#         continue
# # get input in while loop directly and continue to loop again from start

