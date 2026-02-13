import random
easy_words=["apple","banana","mango"]
medium_words=["tiger","lion","elephant"]
hard_words=["python","flask","django"]
print("welcome to the password guessin game..")
print("choosse a difficulty level")
level=input("enter difficulty").lower()
if level=="easy":
    secret=random.choice(easy_words)
elif level=="medium":
    secret=random.choice(medium_words)
elif level=="hard":
    secret=random.choice(hard_words)
else:
    print("invalid input defaulting to easy")
    secret=random.choice(easy_words)

attempt=0
while True:
    print("guess the correct word")
    guess=input("enter the guess").lower().strip()
    attempt+=1
    if guess==secret:
        print(f"YOUR GUESS IS CORRECT and you guessed at {attempt} attemps")
        break

    hint=""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print(f"hint={hint}")
print("game over")
