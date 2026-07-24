import random

lives = 6

words = ["apple", "banana", "orange", "guitar", "computer", "money", "food", "idea", "minecraft", "sorry", "roblox", "mouse"]

the_secret_word = random.choice(words)   # pick a random word

underscore = []

for letter in the_secret_word:                                     
    underscore.append("_")   # create blanks for each letter

 
print("Display:", " ".join(underscore))
print(f"You have,{lives} lives.")

while "_" in underscore:

    guess = input("Guess a letter(no caps): ").lower()
    

    if guess not in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
                 "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
                 "u", "v", "w", "x", "y", "z"]:
        print("Enter a valid letter!")
        print("Display:", " ".join(underscore))
        continue
        
    if guess in the_secret_word:
        print("Correct, you're right!")

        for _ in range(len(the_secret_word)):
            if the_secret_word[_] == guess:
                underscore[_] = guess   # reveal correct letters

    else:
        print("Wrong!")
        
        lives = lives - 1
        if lives  == 0:
            print("You lose." * 100)
            print(f"The word was, {the_secret_word}. ")
            break

        
        print(f"You have {lives} lives. ")
        
        


    print("Display:", " ".join(underscore))
