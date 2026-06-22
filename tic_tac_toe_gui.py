"""
Tic Tac Toe — two-player GUI built with Tkinter.
Run with:  python tic_tac_toe_gui.py
"""

from __future__ import annotations

import tkinter as tk

# All 8 winning combinations (row-major indices 0–8)
WIN_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
    [0, 4, 8], [2, 4, 6],              # diagonals
]

PLAYER_COLOR = {"X": "#1565C0", "O": "#C62828"}
WIN_COLOR = "#F0C040"
BTN_FONT = ("Helvetica", 28, "bold")
LABEL_FONT = ("Helvetica", 13)
STATUS_FONT = ("Helvetica", 14, "bold")


class TicTacToe:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        # Persistent scores — survive individual round resets
        self.scores: dict[str, int] = {"X": 0, "O": 0, "Draw": 0}

        # Per-round state
        self.board: list[str | None] = [None] * 9
        self.current_player: str = "X"
        self.game_over: bool = False

        self._build_ui()

    # ------------------------------------------------------------------ #
    # UI construction
    # ------------------------------------------------------------------ #

    def _build_ui(self) -> None:
        # --- scoreboard ---
        self.score_label = tk.Label(
            self.root,
            text=self._score_text(),
            font=LABEL_FONT,
            pady=6,
        )
        self.score_label.pack()

        # --- status line ---
        self.status_label = tk.Label(
            self.root,
            text=f"Player {self.current_player}'s turn",
            font=STATUS_FONT,
            pady=4,
        )
        self.status_label.pack()

        # --- 3×3 grid ---
        grid_frame = tk.Frame(self.root, bg="#333333", padx=3, pady=3)
        grid_frame.pack()

        self.buttons: list[tk.Button] = []
        for i in range(9):
            row, col = divmod(i, 3)
            btn = tk.Button(
                grid_frame,
                text="",
                font=BTN_FONT,
                width=4,
                height=2,
                bg="#FFFFFF",
                relief=tk.FLAT,
                # Use a default argument to capture `i` in the closure
                command=lambda idx=i: self.on_click(idx),
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
            self.buttons.append(btn)

        # --- reset button ---
        tk.Button(
            self.root,
            text="Reset",
            font=LABEL_FONT,
            command=self.reset_board,
            padx=12,
            pady=6,
        ).pack(pady=10)

    # ------------------------------------------------------------------ #
    # Game logic
    # ------------------------------------------------------------------ #

    def on_click(self, idx: int) -> None:
        """Handle a cell click: place mark, check win/draw, toggle player."""
        if self.game_over or self.board[idx] is not None:
            return

        player = self.current_player
        self.board[idx] = player
        btn = self.buttons[idx]
        btn.config(text=player, fg=PLAYER_COLOR[player], state=tk.DISABLED)

        winning_line = self.check_winner()
        if winning_line:
            self.game_over = True
            self.scores[player] += 1
            self.highlight_winner(winning_line)
            self.status_label.config(
                text=f"Player {player} wins!",
                fg=PLAYER_COLOR[player],
            )
            self.update_scoreboard()
        elif None not in self.board:
            # Board full, no winner → draw
            self.game_over = True
            self.scores["Draw"] += 1
            self.status_label.config(text="It's a draw!", fg="#555555")
            self.update_scoreboard()
        else:
            self.current_player = "O" if player == "X" else "X"
            self.status_label.config(
                text=f"Player {self.current_player}'s turn",
                fg="#000000",
            )

    def check_winner(self) -> list[int] | None:
        """Return the winning triple's indices, or None if no winner yet."""
        for line in WIN_LINES:
            a, b, c = line
            if (
                self.board[a] is not None
                and self.board[a] == self.board[b] == self.board[c]
            ):
                return line
        return None

    def highlight_winner(self, cells: list[int]) -> None:
        """Change the background of winning buttons to gold."""
        for idx in cells:
            self.buttons[idx].config(bg=WIN_COLOR)

    # ------------------------------------------------------------------ #
    # Helpers
    # ------------------------------------------------------------------ #

    def _score_text(self) -> str:
        return (
            f"X: {self.scores['X']}   |   "
            f"O: {self.scores['O']}   |   "
            f"Draws: {self.scores['Draw']}"
        )

    def update_scoreboard(self) -> None:
        self.score_label.config(text=self._score_text())

    def reset_board(self) -> None:
        """Clear the board and start a new round; scores are preserved."""
        self.board = [None] * 9
        self.current_player = "X"
        self.game_over = False

        for btn in self.buttons:
            btn.config(text="", bg="#FFFFFF", fg="#000000", state=tk.NORMAL)

        self.status_label.config(
            text=f"Player {self.current_player}'s turn",
            fg="#000000",
        )


def main() -> None:
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()


if __name__ == "__main__":
    main()
