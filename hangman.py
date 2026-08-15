import random
import json

def menu():
    categories=["Marvel", "Animals", "Cartoon", "Minecraft"]
    global category
    print("Pick a category:")
    print("1. Marvel \n2. Animals \n3. Cartoons \n4. Minecraft")
    option=input()
    while not option.isdigit() or int(option)<=0 or int(option)>len(categories):
        print("Invalid choice:")
        option=input("Please pick again: ")
    option=int(option)
    category =(categories[option-1])
def getWord(category):
    word=[]
    category_filepath = "words/" + category + ".json"
    with open(category_filepath, "r") as file:
        words = json.load(file)
    initial=random.choice(words)
    for i in range (len(initial)):
        word.append(initial[i]);
    return word

menu()

incorrect=[]
word=getWord(category)
stages = [
    "",
    " O",
    " O\n |",
    " O\n/|",
    " O\n/|\\",
    " O\n/|\\\n/",
    " O\n/|\\\n/ \\"
]


def set_guess(word):
    guess=[]
    for i in range(len(word)):
        if word[i]==" ":
            guess.append(" ")
        else:
            guess.append("-")
    return guess
guess=set_guess(word)

print(*guess)
correct=False
while correct==False:
    letter=str(input("\nenter a letter:")).lower()
    while len(letter)!=1 or letter.isnumeric():
        print("Invalid guess.")
        letter=str(input("\nenter a letter:")).lower()
    found=False
    for i in range(len(word)):
        if letter==word[i]:
            guess[i]=letter
            found=True
    if found==False:
        incorrect.append(letter)
    if guess==word:
        correct=True
        break
    print(*guess)
    print("incorrect guesses:", *incorrect)
    if len(incorrect) <len(stages)-1:
        print(stages[len(incorrect)])
    else:
        print(stages[len(incorrect)])
        break
if correct:
    print("\nYou win! You guess the word correctly -", ''.join(word))
else:
    print("\nYou ran out of guesses! The word was ",''.join(word))
    
