import json 

class Player:
    def __init__(self,username,score,category,difficulty,mistakes):
        self.username = username
        self.score = score
        self.category = category
        self.difficulty = difficulty
        self.mistakes = mistakes

    def to_dict(self):
        return {"username": self.username, "score": self.score, "category": self.category,"difficulty": self.difficulty ,"mistakes": self.mistakes}


class ScoreCalculator:
    DIFFICULTY_POINTS = {4: 200, 6: 100, 8: 50}
    @staticmethod
    def calculate(word, max_guesses, incorrect):
        score = ScoreCalculator.DIFFICULTY_POINTS[max_guesses] + len(word) * 10
        score -= len(incorrect) * 25
        return max(0, score)

class Leaderboard:
    def __init__(self,filename="leaderboard.json"):
        self.filename=filename
        self.players = []
        self.load()

    def load(self):
        try:
            with open(self.filename,"r") as file:
                leaderboard = json.load(file)
            for player in leaderboard:
                self.players.append(Player(player["username"],player["score"],player["category"],player["difficulty"],player["mistakes"]))
        except FileNotFoundError:
            self.players = []

    def save(self):
        with open(self.filename,"w") as file:
            json.dump([player.to_dict() for player in self.players], file, indent=4)

    def add_player(self, player):
        self.players.append(player)
        self.save()

    def get_leaderboard(self):
        return sorted(self.players, key=lambda player: player.score, reverse=True)

    def display(self):
        leaderboard = self.get_leaderboard()
        print("\n===================================")
        print("            LEADERBOARD")
        print("===================================")

        for position, player in enumerate(leaderboard[:10],start=1):
            print(f"{position:<3}"f"{player.username:<15}"f"{player.score:<10}"f"{player.category}")
