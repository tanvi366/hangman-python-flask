import flask
import random
import json

from leaderboard import *

class GameSetup:
    CATEGORIES = ["Superheros", "Animals", "Cartoon", "Minecraft"]

    DIFFICULTIES = {1: 8, 2: 6, 3: 4}

    @staticmethod
    def pick_category():
        print("\nPick a Category:")
        print("1. Superheros \n2. Animals \n3. Cartoons \n4. Minecraft")
        option=input()
        while not option.isdigit() or int(option) not in range(0,len(GameSetup.CATEGORIES)):
            print("Invalid choice:")
            option = input("Please pick again:")
        return GameSetup.CATEGORIES[int(option) - 1]


    @staticmethod
    def pick_difficulty():
        print("\nChoose difficulty: ")
        print("1. Easy    - 8 lives \n2. Medium  - 6 lives \n3. Hard    - 4 lives")
        option=input()
        while not option.isdigit() or int(option) not in GameSetup.DIFFICULTIES:
            print("Invalid choice:")
            option=input("Please pick again: ")
        return GameSetup.DIFFICULTIES[int(option)]

    @staticmethod
    def get_difficulty_name(max_guesses):
        difficulties={4:"Hard", 6:"Medium", 8:"Easy"}
        return difficulties[max_guesses]
    

class HangmanGame:
    def __init__(self,category,max_guesses,username, word=None, guess=None, guessed=None,incorrect=None):
        self.category = category
        self.max_guesses = max_guesses
        self.username = username

        self.word = word if word else self.get_word()
        self.guess = guess if guess else self.set_guess()

        self.guessed = guessed if guessed else []
        self.incorrect = incorrect if incorrect else []
        self.correct = False

    def get_word(self):
        filepath = "words/" + self.category + ".json"
        with open(filepath, "r") as file:
            words = json.load(file)
        return list(random.choice(words).lower())

    def set_guess(self):
        guess = []
        for i in range(len(self.word)):
            if not self.word[i].isalpha():
                guess.append(self.word[i])
            else:
                guess.append("_")
        return guess

    def draw_hangman(self):
        if self.max_guesses == 4:
            stages = [
                "",
                " O",
                " O\n |",
                " O\n/|\\",
                " O\n/|\\\n/ \\"
            ]
        elif self.max_guesses == 6:
            stages = [
                "",
                " O",
                " O\n |",
                " O\n/|",
                " O\n/|\\",
                " O\n/|\\\n/",
                " O\n/|\\\n/ \\"
            ]
        else:
            stages = [
                "",
                " O",
                " O\n |",
                " O\n/|",
                " O\n/|\\",
                " O\n/|\\\n/",
                " O\n/|\\\n/ \\",
                " O\n/|\\\n/ \\\n===",
                " O\n/|\\\n/ \\\n===\n ||"
            ]
        return stages[min(len(self.incorrect),self.max_guesses)]

    def display_word(self):
        return "".join(self.word)
        #print("Word: ", *self.guess)

    def display_guess(self):
        return "".join(self.guess)

    def get_letter(self,letter):
        letter = letter.lower()
        if len(letter) != 1 or letter.isnumeric() or not letter.isalpha():
            return "Invalid"
        if (letter in self.incorrect) or (letter in self.guessed):
            return "You have already guessed this."
        return letter


    def make_guess(self,letter):
        self.guessed.append(letter)
        found = False
        for i in range(len(self.word)):
            if letter == self.word[i]:
                self.guess[i] = letter
                found = True

        if not found:
            if len(letter)==1:
                self.incorrect.append(letter)

    def has_won(self):
        return self.guess == self.word

    def has_lost(self):
        return len(self.incorrect) >= self.max_guesses

    def calculate_score(self):
        return ScoreCalculator.calculate(self.word,self.max_guesses,self.incorrect)

    def get_incorrect(self):
        return self.incorrect
    
    def play(self):
        print("\nWord:", *self.guess)
        while not self.has_won() and not self.has_lost():
            letter = self.get_letter()
            self.make_guess(letter)
            print()
            self.display_word()
            print("Incorrect:", *self.incorrect)
            print(self.draw_hangman())
        if  self.has_won():
            print("\nYou win!")
        else:
            print("\nYou ran out of guesses!")
        print("Word: ", ''.join(self.word).upper())
        score = self.calculate_score()
        print("Score:", score)
        return score
        
def main():
    print("=============================")
    print("            Hangman")
    print("=============================")

    username = input("Enter your username:" ).strip()

    while not username:
        print("\nUsername cannot be empty.")
        username = input("Enter your username: ").strip()

    category = GameSetup.pick_category()
    max_guesses = GameSetup.pick_difficulty()
    game = HangmanGame(category, max_guesses,username)
    score = game.play()
    if score > 0:
        difficulty = GameSetup.get_difficulty_name(max_guesses)
        player = Player(username,score,category,difficulty,len(game.incorrect))
    leaderboard = Leaderboard()
    leaderboard.add_player(player)
    leaderboard.display()

if __name__ == "__main__":
    main()