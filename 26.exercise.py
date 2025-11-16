# Nummber Guessing Game
# Make a variable like winning and assiggn any number to it
# Ask user to guess a number
# if user guessed correctly then print "YOU WIN"
# if user didnt guessed correctly then :
    #if user guessed lower than actual number then print "Too low"
    #if user guessed higher than actual number then print "too high"

winning_number = 31
guessed_number = int(input("Guess a No:  "))
# or
# guessed_number = input("Guess a No:  ")
# guessed_number = int(guessed_number)

if winning_number == guessed_number:
    print("YOU WIN!!!")
else:
    if winning_number > guessed_number:
        print("Too low")
    else:
        print("Too high")