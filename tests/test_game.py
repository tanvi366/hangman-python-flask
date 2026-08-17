from game import HangmanGame

def test_game_starts_with_hidden_word():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    assert game.display_guess() == "___"

def test_correct_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    game.make_guess("c")
    assert game.display_guess() == "c__"
    assert "c" in game.guessed
    assert "c" not in game.incorrect

def test_incorrect_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    game.make_guess("e")
    assert game.display_guess() == "___"
    assert "e"  in game.guessed
    assert "e"  in game.incorrect
    assert len(game.incorrect) == 1 

def test_player_wins():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    game.make_guess("c")
    game.make_guess("a")
    game.make_guess("t")

    assert game.has_won()
    assert not game.has_lost()

def test_player_loses():
    game = HangmanGame("Animals", 4, "TestUser", word=list("cat"))
    game.make_guess("x")
    game.make_guess("y")
    game.make_guess("t")
    game.make_guess("a")
    game.make_guess("h")
    game.make_guess("y")

    assert game.has_lost()
    assert not game.has_won()

def test_player_has_not_lost_before_max_guesses():
    game = HangmanGame("Animals", 4, "TestUser", word=list("cat"))
    game.make_guess("x")
    game.make_guess("y")
    game.make_guess("r")
    assert not game.has_lost()

def test_empty_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    result = game.get_letter("")
    assert result == "Invalid"

def test_numeric_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    result = game.get_letter("5")
    assert result == "Invalid"
    assert game.guessed == []
    assert game.incorrect == []
    assert game.display_guess() == "___"

def test_special_character_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    result = game.get_letter("£")
    assert result == "Invalid"
    

def test_multiple_character_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    result = game.get_letter("ab")
    assert result == "Invalid"

def test_repeated_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    game.make_guess("c")
    result = game.get_letter("c")
    assert result == "You have already guessed this."

def test_repeated_incorrect_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    game.make_guess("z")
    result = game.get_letter("z")
    assert result == "You have already guessed this."

def test_uppercase_guess():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    letter = game.get_letter("C")
    assert letter == "c"
    game.make_guess(letter)
    assert game.display_guess() == "c__"

def test_spaces_and_punctuation_are_revealed():
    game = HangmanGame("Superheros", 8, "TestUser", word=list("ant-man"))
    assert game.display_guess() == "___-___"
    game = HangmanGame("Superheros", 8, "TestUser", word=list("professor x"))
    assert game.display_guess() == "_________ _"

def test_hangman_changes_after_mistakes():
    game = HangmanGame("Animals", 8, "TestUser", word=list("cat"))
    first_stage = game.draw_hangman()
    game.make_guess("x")
    second_stage = game.draw_hangman()
    assert first_stage != second_stage