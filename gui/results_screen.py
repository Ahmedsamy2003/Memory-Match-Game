
import tkinter as tk


class ResultsScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        self.build_screen()


    def build_screen(self):

        result = self.app.controller.get_last_result()

        # Congratulations
        title = tk.Label(
            self,
            text="CONGRATULATIONS!",
            font=("Arial", 30, "bold"),
            bg="#172033",
            fg="#F5C451"
        )
        title.pack(pady=(65, 15))


        subtitle = tk.Label(
            self,
            text="You completed the Memory Match game!",
            font=("Arial", 14),
            bg="#172033",
            fg="#AAB4C8"
        )
        subtitle.pack(pady=(0, 30))


        # Score
        score_title = tk.Label(
            self,
            text="YOUR SCORE",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        score_title.pack(pady=5)


        score_label = tk.Label(
            self,
            text=str(result["score"]),
            font=("Arial", 42, "bold"),
            bg="#172033",
            fg="#F5C451"
        )
        score_label.pack(pady=5)


        # Player information
        info_frame = tk.Frame(
            self,
            bg="#24304A",
            padx=35,
            pady=20
        )
        info_frame.pack(pady=25)


        information = [
            ("Player", result["player_name"]),
            ("Difficulty", result["difficulty"]),
            ("Attempts", result["attempts"]),
            ("Time", self.format_time(result["time"]))
        ]


        for label_text, value in information:

            row = tk.Frame(
                info_frame,
                bg="#24304A"
            )
            row.pack(fill="x", pady=7)


            label = tk.Label(
                row,
                text=label_text + ":",
                font=("Arial", 13, "bold"),
                bg="#24304A",
                fg="#AAB4C8",
                width=12,
                anchor="w"
            )
            label.pack(side="left")


            value_label = tk.Label(
                row,
                text=str(value),
                font=("Arial", 13),
                bg="#24304A",
                fg="#FFFFFF",
                width=12,
                anchor="w"
            )
            value_label.pack(side="left")


        # Navigation buttons
        tk.Button(
            self,
            text="Play Again",
            font=("Arial", 13, "bold"),
            bg="#5265E8",
            fg="#FFFFFF",
            width=20,
            height=2,
            bd=0,
            cursor="hand2",
            command=self.app.show_setup_screen
        ).pack(pady=(15, 8))


        tk.Button(
            self,
            text="Main Menu",
            font=("Arial", 12),
            bg="#344054",
            fg="#FFFFFF",
            width=20,
            height=2,
            bd=0,
            cursor="hand2",
            command=self.app.show_main_menu
        ).pack(pady=8)


    def format_time(self, seconds):

        minutes = seconds // 60
        remaining_seconds = seconds % 60

        return f"{minutes:02d}:{remaining_seconds:02d}"
