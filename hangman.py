import random
dictionary=["one","two","three","four","five"]
incorrect=[]
initial=dictionary[random.randint(0,len(dictionary)-1)]
word=[]

stages = [
    "",
    " O",
    " O\n |",
    " O\n/|",
    " O\n/|\\",
    " O\n/|\\\n/",
    " O\n/|\\\n/ \\"
]

for i in range (len(initial)):
    word.append(initial[i]);
guess=["-"]*len(word)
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