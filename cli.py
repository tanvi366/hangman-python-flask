from game import HangmanGame, GameSetup
from leaderboard import Player, Leaderboard
        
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
    print("\nWord:", game.display_guess())
    while not game.has_won() and not game.has_lost():
        letter = input("\nEnter a letter:")
        letter = game.get_letter(letter)

        if letter == "Invalid":
            print("Invalid")
            continue
        if letter == "You have already guessed this.":
            print("You have already guessed this.")
            continue
        game.make_guess(letter)
        print("\nWord:", game.display_guess())
        print("Incorrect:", *game.incorrect)
        print(game.draw_hangman())

    if  game.has_won():
        print("\nYou win!")
    else:
        print("\nYou ran out of guesses!")
    print("Word: ", game.display_word().upper())
    score = game.calculate_score()
    print("Score:", score)
         
    if score > 0:
        difficulty = GameSetup.get_difficulty_name(max_guesses)
        player = Player(username,score,category,difficulty,len(game.incorrect))
        leaderboard = Leaderboard()
        leaderboard.add_player(player)
        leaderboard.display()

if __name__ == "__main__":
    main()