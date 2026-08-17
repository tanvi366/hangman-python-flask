# Hangman

A web-based Hangman game built with Python, Flask and object-oriented
programming.

## Features

- Multiple word categories
- Three difficulty levels
- Dynamic Hangman visualisation
- Input validation
- Duplicate guess detection
- Score calculation
- Persistent JSON leaderboard
- Top 10 leaderboard
- CLI version
- Automated tests with pytest

## Technologies

- Python
- Flask
- HTML/CSS
- JSON
- pytest

## Architecture

The project separates the game logic from the user interface.

- `game.py` contains the core Hangman game logic
- `app.py` handles the Flask web application
- `cli.py` provides a command-line interface
- `leaderboard.py` handles scoring and leaderboard persistence

## Testing

The project contains 20+ automated tests covering:

- Game logic
- Win/loss conditions
- Input validation
- Scoring
- Leaderboard persistence
- Leaderboard sorting

Run tests with:

    python -m pytest

## Running the application

    pip install -r requirements.txt

    python app.py

    Then open the local address shown by Flask.

    CLI version:
        
        python cli.py


## Screenshots

Game

![Hangman game](images/game.png)

Leaderboard

![Leaderboard](images/leaderboard.png)

## Future improvements

- Database-backed leaderboard
- User authentication
- Deployment
- Continuous Integration with GitHub Actions