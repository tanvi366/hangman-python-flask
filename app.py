import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, session, redirect
from game import HangmanGame
from leaderboard import Leaderboard, Player

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
leaderboard=Leaderboard()

@app.route("/")
def home():
    return render_template("home.html")
    #session.clear()
    #return render_template("index.html", setup=True)

@app.route("/start", methods=["GET","POST"])
def start_game():
    if request.method == "GET":
        username = request.args.get("username", "")
        session["username"] = username
        return render_template("index.html", setup=True)
    difficulty = int(request.form.get("difficulty"))
    category = request.form.get("category")

    game = HangmanGame(category, difficulty, session["username"])

    session["category"] = game.category
    session["max_guesses"] = game.max_guesses
    session["username"] = game.username
    session["word"] = game.word
    session["guess"] = game.guess
    session["guessed"] = game.guessed
    session["incorrect"] = game.incorrect
    return redirect("/game")

@app.route("/game", methods=["GET","POST"])
def game_page():
    if "category" not in session:
        return redirect("/")

    game = HangmanGame(
        session["category"],
        session["max_guesses"],
        session["username"],
        session["word"],
        session["guess"],
        session["guessed"],
        session["incorrect"]
    )
    if request.method == "POST":
        if not game.has_won() and not game.has_lost():
            letter = request.form.get("letter")
            if letter:
                letter = game.get_letter(letter)
                if letter:
                    game.make_guess(letter)
        session["guess"] = game.guess
        session["guessed"] = game.guessed
        session["incorrect"] = game.incorrect
        if game.has_won() or game.has_lost():
            if game.has_won():
                outcome="You Win!!"
            else:
                outcome="You Lost!!"
            score = game.calculate_score()
            session["last_score"] = score
            player= Player(session["username"], score, session["category"],session["max_guesses"], len(session["incorrect"]))
            leaderboard.add_player(player)
            return render_template("index.html", outcome=outcome, word=game.display_word(), score=score, restart=True)

    else:
        letter=""
    return render_template("index.html", setup=False, restart=False, word=game.display_word(), guess=game.display_guess(), hangman=game.draw_hangman(), letter=letter, incorrect=" ".join(game.get_incorrect()))


@app.route("/leaderboard")
def leaderboard_page():
    scores = leaderboard.get_leaderboard()
    return render_template("leaderboard.html", scores=scores[0:10])

if __name__=="__main__":
    app.run(debug=True)
