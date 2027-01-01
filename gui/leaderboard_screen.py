
import tkinter as tk


class LeaderboardScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        self.difficulty_var = tk.StringVar(
            master=self,
            value="Easy"
        )

        self.build_screen()


    def build_screen(self):

        # Screen title
        title = tk.Label(
            self,
            text="LEADERBOARD",
            font=("Arial", 28, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(35, 20))


        # Difficulty selection
        difficulty_frame = tk.Frame(
            self,
            bg="#172033"
        )
        difficulty_frame.pack(pady=15)

        for difficulty in ["Easy", "Medium", "Hard"]:

            radio = tk.Radiobutton(
                difficulty_frame,
                text=difficulty,
                variable=self.difficulty_var,
                value=difficulty,
                command=self.refresh_leaderboard,
                font=("Arial", 13, "bold"),
                bg="#172033",
                fg="#FFFFFF",
                selectcolor="#344054",
                activebackground="#172033",
                activeforeground="#FFFFFF"
            )

            radio.pack(side="left", padx=15)


        # Table frame
        self.table_frame = tk.Frame(
            self,
            bg="#172033"
        )
        self.table_frame.pack(
            fill="x",
            padx=50,
            pady=25
        )


        # Display the initial leaderboard
        self.refresh_leaderboard()


        # Back button
        back_button = tk.Button(
            self,
            text="Main Menu",
            font=("Arial", 12, "bold"),
            bg="#344054",
            fg="#FFFFFF",
            width=18,
            height=2,
            bd=0,
            cursor="hand2",
            command=self.app.show_main_menu
        )

        back_button.pack(pady=20)


    def refresh_leaderboard(self):

        # Remove the previous table contents
        for widget in self.table_frame.winfo_children():
            widget.destroy()


        difficulty = self.difficulty_var.get()

        scores = self.app.controller.get_leaderboard(difficulty)


        # Table headers
        headers = [
            "Rank",
            "Player",
            "Attempts",
            "Time",
            "Score"
        ]

        for column, header in enumerate(headers):

            label = tk.Label(
                self.table_frame,
                text=header,
                font=("Arial", 12, "bold"),
                bg="#344054",
                fg="#F5C451",
                padx=10,
                pady=12
            )

            label.grid(
                row=0,
                column=column,
                sticky="nsew",
                padx=2,
                pady=2
            )


        # Empty leaderboard
        if not scores:

            empty_label = tk.Label(
                self.table_frame,
                text="No scores recorded for this difficulty yet.",
                font=("Arial", 13),
                bg="#172033",
                fg="#AAB4C8"
            )

            empty_label.grid(
                row=1,
                column=0,
                columnspan=5,
                pady=30
            )

            return


        # Display leaderboard records
        for rank, score in enumerate(scores, start=1):

            values = [
                rank,
                score["player_name"],
                score["attempts"],
                self.format_time(score["time"]),
                score["score"]
            ]

            for column, value in enumerate(values):

                label = tk.Label(
                    self.table_frame,
                    text=str(value),
                    font=("Arial", 11),
                    bg="#24304A",
                    fg="#FFFFFF",
                    padx=10,
                    pady=10
                )

                label.grid(
                    row=rank,
                    column=column,
                    sticky="nsew",
                    padx=2,
                    pady=2
                )


        # Make table columns expand equally
        for column in range(5):
            self.table_frame.grid_columnconfigure(
                column,
                weight=1
            )


    def format_time(self, seconds):

        minutes = seconds // 60
        remaining_seconds = seconds % 60

        return f"{minutes:02d}:{remaining_seconds:02d}"
