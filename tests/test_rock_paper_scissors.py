import builtins
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rock_paper_scissors import RockPaperScissors


@pytest.mark.parametrize(
    "player,computer,expected",
    [
        ("rock", "rock", "draw"),
        ("paper", "paper", "draw"),
        ("scissors", "scissors", "draw"),
        ("rock", "scissors", "player"),
        ("paper", "rock", "player"),
        ("scissors", "paper", "player"),
        ("rock", "paper", "computer"),
        ("paper", "scissors", "computer"),
        ("scissors", "rock", "computer"),
    ],
)
def test_determine_winner_all_outcomes(player, computer, expected):
    assert RockPaperScissors.determine_winner(player, computer) == expected


def test_play_round_invalid_input_does_not_change_score(monkeypatch, capsys):
    game = RockPaperScissors()
    monkeypatch.setattr(builtins, "input", lambda _: "lizard")

    result = game.play_round()

    assert result is None
    assert (game.wins, game.losses, game.draws) == (0, 0, 0)
    out = capsys.readouterr().out
    assert "Invalid choice" in out


def test_play_round_player_win_updates_score(monkeypatch, capsys):
    game = RockPaperScissors()
    monkeypatch.setattr(builtins, "input", lambda _: "rock")
    monkeypatch.setattr(game, "get_computer_choice", lambda: "scissors")

    result = game.play_round()

    assert result == "player"
    assert (game.wins, game.losses, game.draws) == (1, 0, 0)
    out = capsys.readouterr().out
    assert "You Win" in out


def test_play_round_handles_eof_gracefully(monkeypatch, capsys):
    game = RockPaperScissors()

    def _raise_eof(_):
        raise EOFError

    monkeypatch.setattr(builtins, "input", _raise_eof)

    result = game.play_round()

    assert result is None
    out = capsys.readouterr().out
    assert "Thanks for playing!" in out
