import sys

from src.game_core.game import CoreGameEngine
from src.high_score import HighScore
from src.parser import parse_config


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py <config_file>", file=sys.stderr)
        sys.exit(1)
    path = sys.argv[1]
    try:
        config_file = parse_config(path)
    except OSError as e:
        print(f"Cannot open '{path}': {e.strerror or e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Invalid content in file '{path}': {e}", file=sys.stderr)
        sys.exit(1)
    high_score = HighScore()
    high_score.load(config_file.highscore_filename)
    engine = CoreGameEngine(config=config_file)
    engine.run_loop(high_score)
    high_score.save(config_file.highscore_filename)


if __name__ == "__main__":
    main()
