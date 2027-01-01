
import tkinter as tk

from game.game import GameStatus


class GameScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        self.mismatch_job = None
        self.timer_job = None

        self.build_screen()


    def build_screen(self):

        game = self.app.controller.get_current_game()

        # Player information
        title = tk.Label(
            self,
            text=f"Memory Match - {game.player_name}",
            font=("Arial", 24, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(20, 10))


        difficulty_label = tk.Label(
            self,
            text=f"Difficulty: {game.difficulty}",
            font=("Arial", 13),
            bg="#172033",
            fg="#AAB4C8"
        )
        difficulty_label.pack(pady=5)


        # Statistics
        stats_frame = tk.Frame(
            self,
            bg="#172033"
        )
        stats_frame.pack(pady=15)


        self.timer_label = tk.Label(
            stats_frame,
            text="Time: 00:00",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#FFFFFF",
            width=15
        )
        self.timer_label.pack(side="left", padx=20)


        self.attempts_label = tk.Label(
            stats_frame,
            text="Attempts: 0",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#FFFFFF",
            width=15
        )
        self.attempts_label.pack(side="left", padx=20)


        # Card grid
        self.cards_frame = tk.Frame(
            self,
            bg="#172033"
        )
        self.cards_frame.pack(pady=20)


        self.card_buttons = []

        columns_by_difficulty = {
            "Easy": 4,
            "Medium": 4,
            "Hard": 6
        }

        columns = columns_by_difficulty[game.difficulty]

        cards = game.board.get_cards()

        for position, card in enumerate(cards):

            button = tk.Button(
                self.cards_frame,
                text="?",
                font=("Arial", 18, "bold"),
                width=5,
                height=2,
                bg="#5265E8",
                fg="#FFFFFF",
                activebackground="#3949AB",
                activeforeground="#FFFFFF",
                bd=0,
                cursor="hand2",
                command=lambda pos=position: self.on_card_click(pos)
            )

            row = position // columns
            column = position % columns

            button.grid(
                row=row,
                column=column,
                padx=6,
                pady=6
            )

            self.card_buttons.append(button)


        # Control buttons
        controls_frame = tk.Frame(
            self,
            bg="#172033"
        )
        controls_frame.pack(pady=15)


        restart_button = tk.Button(
            controls_frame,
            text="Restart",
            font=("Arial", 12, "bold"),
            bg="#5265E8",
            fg="#FFFFFF",
            width=15,
            command=self.app.restart_game
        )
        restart_button.pack(side="left", padx=10)


        menu_button = tk.Button(
            controls_frame,
            text="Main Menu",
            font=("Arial", 12, "bold"),
            bg="#344054",
            fg="#FFFFFF",
            width=15,
            command=self.app.return_to_menu
        )
        menu_button.pack(side="left", padx=10)


    def on_card_click(self, position):

        game = self.app.controller.get_current_game()

        result = self.app.controller.select_card(position)

        if result == "invalid":
            return

        self.update_card_display()

        self.update_attempts()

        # Start timer after the first valid card selection
        if self.timer_job is None:
            self.update_timer()

        # Handle mismatched cards
        if result == "mismatch":

            self.mismatch_job = self.after(
                1000,
                self.hide_mismatched_cards
            )

        # Handle completed game
        elif game.status == GameStatus.COMPLETED:

            self.app.show_results_screen()


    def update_card_display(self):

        game = self.app.controller.get_current_game()

        for position, card in enumerate(game.board.get_cards()):

            if card.state.value == "hidden":

                self.card_buttons[position].config(
                    text="?",
                    bg="#5265E8",
                    state="normal"
                )

            else:

                self.card_buttons[position].config(
                    text=card.value,
                    bg="#344054",
                    state="disabled"
                )


    def hide_mismatched_cards(self):

        game = self.app.controller.get_current_game()

        game.hide_unmatched_cards()

        self.mismatch_job = None

        self.update_card_display()


    def update_attempts(self):

        game = self.app.controller.get_current_game()

        self.attempts_label.config(
            text=f"Attempts: {game.attempts}"
        )


    def update_timer(self):

        game = self.app.controller.get_current_game()

        elapsed_time = int(game.get_elapsed_time())

        minutes = elapsed_time // 60
        seconds = elapsed_time % 60

        self.timer_label.config(
            text=f"Time: {minutes:02d}:{seconds:02d}"
        )

        if game.status != GameStatus.COMPLETED:

            self.timer_job = self.after(
                1000,
                self.update_timer
            )

        else:

            self.timer_job = None


    def cancel_pending_jobs(self):

        if self.mismatch_job is not None:

            self.after_cancel(self.mismatch_job)
            self.mismatch_job = None


        if self.timer_job is not None:

            self.after_cancel(self.timer_job)
            self.timer_job = None
