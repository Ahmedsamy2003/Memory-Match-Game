import json
import os
import tempfile

class ScoreRepository:

    def __init__(self, file_path="data/scores.json"):
        self._file_path = file_path
        self._scores = []

        self.load_scores()

    
    
    def load_scores(self):

        if not os.path.exists(self._file_path):
            self._scores = []
            return

        try:
            with open(self._file_path, "r") as file:
                loaded_scores = json.load(file)

            if not isinstance(loaded_scores, list):
                raise ValueError("Invalid scores file structure.")

            if not all(isinstance(score, dict) for score in loaded_scores):
                raise ValueError("Invalid score record.")

            self._scores = loaded_scores

        except (json.JSONDecodeError, ValueError):

            backup_path = self._file_path + ".corrupted"
            counter = 1

            while os.path.exists(backup_path):
                backup_path = self._file_path + f".corrupted.{counter}"
                counter += 1

            os.replace(self._file_path, backup_path)

            self._scores = []

        except OSError:
            self._scores = []



    
    def save_score(self, score_data):

        updated_scores = self._scores + [score_data]

        directory = os.path.dirname(self._file_path)

        if directory:
            os.makedirs(directory, exist_ok=True)

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=directory or ".",
                delete=False
            ) as file:

                json.dump(updated_scores, file, indent=4)
                temp_path = file.name

            os.replace(temp_path, self._file_path)

            self._scores = updated_scores

        except OSError:
            raise

        finally:
            if temp_path is not None and os.path.exists(temp_path):
                os.remove(temp_path)



    def get_all_scores(self):
        return self._scores.copy()