"""Simple CLI Rock-Paper-Scissors game.

Preserves original gameplay while improving robustness and testability.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class RockPaperScissors:
    choices: list[str] = field(default_factory=lambda: ["rock", "paper", "scissors"])
    wins: int = 0
    losses: int = 0
    draws: int = 0

    def get_computer_choice(self) -> str:
        return random.choice(self.choices)

    @staticmethod
    def determine_winner(player: str, computer: str) -> str:
        if player == computer:
            return "draw"
        if (player == "rock" and computer == "scissors") or (
            player == "paper" and computer == "rock"
        ) or (player == "scissors" and computer == "paper"):
            return "player"
        return "computer"

    def _read_input(self, prompt: str) -> Optional[str]:
        try:
            return input(prompt)
        except (EOFError, KeyboardInterrupt):
            print("\nThanks for playing!")
            return None

    def play_round(self) -> Optional[str]:
        print("\n--- Rock, Paper, Scissors ---")
        print("Choose: rock, paper, or scissors")

        raw_choice = self._read_input("Your choice: ")
        if raw_choice is None:
            return None

        player_choice = raw_choice.lower().strip()
        if player_choice not in self.choices:
            print("Invalid choice! Please try again.")
            return None

        computer_choice = self.get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = self.determine_winner(player_choice, computer_choice)
        if result == "draw":
            self.draws += 1
            print("It's a draw!")
        elif result == "player":
            self.wins += 1
            print("You Win! 🎉")
        else:
            self.losses += 1
            print("Computer Wins! 💻")

        return result

    def show_scoreboard(self) -> None:
        print("\n--- Scoreboard ---")
        print(f"You: {self.wins}, Computer: {self.losses}, Draws: {self.draws}")


def main() -> None:
    game = RockPaperScissors()

    while True:
        game.play_round()
        game.show_scoreboard()

        play_again_raw = game._read_input("\nPlay again? (y/n): ")
        if play_again_raw is None:
            break

        play_again = play_again_raw.lower().strip()
        if play_again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
