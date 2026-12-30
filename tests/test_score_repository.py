
import os
import json
import tempfile

from game.score_repository import ScoreRepository


# Test 1: Repository starts with an empty list
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    repository = ScoreRepository(file_path)

    assert repository.get_all_scores() == []

    print("Empty repository test passed!")


# Test 2: Save one score
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    repository = ScoreRepository(file_path)

    score = {
        "player_name": "Ahmed",
        "difficulty": "Easy",
        "attempts": 8,
        "time": 60,
        "score": 780
    }

    repository.save_score(score)

    assert repository.get_all_scores() == [score]
    assert os.path.exists(file_path)

    print("Save score test passed!")


# Test 3: Save multiple scores
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    repository = ScoreRepository(file_path)

    score1 = {
        "player_name": "Ahmed",
        "difficulty": "Easy",
        "attempts": 8,
        "time": 60,
        "score": 780
    }

    score2 = {
        "player_name": "Ali",
        "difficulty": "Medium",
        "attempts": 10,
        "time": 75,
        "score": 1750
    }

    repository.save_score(score1)
    repository.save_score(score2)

    assert len(repository.get_all_scores()) == 2

    print("Multiple scores test passed!")


# Test 4: Load previously saved scores
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    score = {
        "player_name": "Omar",
        "difficulty": "Hard",
        "attempts": 15,
        "time": 100,
        "score": 2750
    }

    with open(file_path, "w") as file:
        json.dump([score], file)

    repository = ScoreRepository(file_path)

    assert repository.get_all_scores() == [score]

    print("Load existing scores test passed!")


# Test 5: Handle corrupted JSON
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    with open(file_path, "w") as file:
        file.write("{ invalid json")

    repository = ScoreRepository(file_path)

    assert repository.get_all_scores() == []

    print("Corrupted JSON test passed!")


# test 6: Handle corrupted JSON & create backup
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    with open(file_path, "w") as file:
        file.write("{ invalid json")

    repository = ScoreRepository(file_path)

    backup_path = file_path + ".corrupted"

    assert os.path.exists(backup_path)
    assert repository.get_all_scores() == []

    print("Corrupted file backup test passed!")


# Test 7: Handle invalid JSON structure
with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    with open(file_path, "w") as file:
        json.dump({"player_name": "Ahmed", "score": 780}, file)

    repository = ScoreRepository(file_path)

    backup_path = file_path + ".corrupted"

    assert os.path.exists(backup_path)
    assert repository.get_all_scores() == []

    print("Invalid JSON structure test passed!")




# Test 8: Failed save preserves existing records

with tempfile.TemporaryDirectory() as temp_dir:

    file_path = os.path.join(temp_dir, "scores.json")

    repository = ScoreRepository(file_path)

    score1 = {
        "player_name": "Ahmed",
        "difficulty": "Easy",
        "attempts": 8,
        "time": 60,
        "score": 780
    }

    repository.save_score(score1)

    score2 = {
        "player_name": "Ali",
        "difficulty": "Medium",
        "attempts": 10,
        "time": 75,
        "score": 1750
    }

    original_scores = repository.get_all_scores()

    repository._file_path = temp_dir
    try:
        repository.save_score(score2)
        assert False, "Expected OSError"
    except OSError:
        pass

    assert repository.get_all_scores() == original_scores

    print("Failed save protection test passed!")
