from leaderboard import ScoreCalculator

def test_easy_score():
    score = ScoreCalculator.calculate(list("cat"), 8, [])
    assert score == 80

def test_mistakes_reduce_score():
    score = ScoreCalculator.calculate(list("cat"), 8, ["x","y"])
    assert score == 30

def test_score_cannot_be_negative():
    score = ScoreCalculator.calculate(list("cat"), 8, ["x","y","f","w"])
    assert score == 0
