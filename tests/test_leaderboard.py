from leaderboard import Leaderboard, Player

def test_leaderboard_add_player(tmp_path):
    filename = tmp_path / "leaderboard.json"
    leaderboard = Leaderboard(filename)
    player = Player("TestUser", 500, "Animals", 8, 2)
    leaderboard.add_player(player)
    scores = leaderboard.get_leaderboard()
    assert len(scores) == 1
    assert scores[0].username == "TestUser"
    assert scores[0].score == 500

def test_leaderboard_sorts_by_score(tmp_path):
    filename = tmp_path / "leaderboard.json"
    leaderboard = Leaderboard(filename)
    player1 = Player("TestUser1", 200, "Animals", 8, 2)
    player2 = Player("TestUser2", 500, "Animals", 8, 1)
    leaderboard.add_player(player1)
    leaderboard.add_player(player2)
    scores = leaderboard.get_leaderboard()
    assert scores[0].username == "TestUser2"
    assert scores[1].username == "TestUser1"