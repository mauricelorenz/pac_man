import json
import sys
from typing import Any, Dict, List


class HighScore:
    def __init__(self) -> None:
        self.entries: List[Dict[str, Any]] = []

    def load(self, path: str) -> None:
        try:
            with open(path) as f:
                high_score = json.load(f)
        except OSError as e:
            print(
                f"Cannot open '{path}': {e.strerror or e}. "
                f"Creating new high score",
                file=sys.stderr
            )
            return
        except ValueError as e:
            print(
                f"Invalid content in file '{path}': {e}. "
                f"Creating new high score",
                file=sys.stderr
            )
            return
        if not isinstance(high_score, list):
            print("Invalid format. Creating new high score", file=sys.stderr)
            return
        for entry in high_score:
            if (
                not isinstance(entry, dict)
                or entry.keys() != {"name", "score"}
            ):
                print("Malformed entry. Skipping", file=sys.stderr)
                continue
            if not self._validate_name(entry["name"]):
                continue
            if not self._validate_score(entry["score"]):
                continue
            self.entries.append(entry)
        self.entries.sort(key=lambda e: e["score"], reverse=True)

    def add(self, name: str, score: int) -> bool:
        if self._validate_name(name):
            self.entries.append({"name": name, "score": score})
            self.entries.sort(key=lambda e: e["score"], reverse=True)
            return True
        return False

    def save(self, path: str) -> None:
        try:
            with open(path, "w") as f:
                json.dump(self.entries, f, sort_keys=True, indent=2)
        except OSError as e:
            print(
                f"Cannot write to '{path}': {e.strerror or e}.",
                file=sys.stderr
            )

    def _validate_name(self, name: Any) -> bool:
        if not isinstance(name, str):
            self._log_warning("name", "Not a string")
            return False
        if not name.strip():
            self._log_warning("name", "Empty value")
            return False
        if len(name) > 10:
            self._log_warning("name", "Too long")
            return False
        if not name.replace(" ", "").isalnum():
            self._log_warning("name", "Invalid characters")
            return False
        return True

    def _validate_score(self, score: Any) -> bool:
        if not isinstance(score, int):
            self._log_warning("score", "Not an integer")
            return False
        if isinstance(score, bool):
            self._log_warning("score", "Cannot be bool")
            return False
        if score < 0:
            self._log_warning("score", "Negative integer")
            return False
        return True

    @staticmethod
    def _log_warning(key: str, message: str) -> None:
        print(
            f"Invalid value for key '{key}': {message}. Skipping",
            file=sys.stderr
        )
