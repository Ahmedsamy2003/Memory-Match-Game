
import tkinter as tk


class SetupScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        title = tk.Label(
            self,
            text="NEW GAME",
            font=("Arial", 30, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(70, 40))


        # Player name
        name_label = tk.Label(
            self,
            text="Enter your name",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        name_label.pack(pady=10)


        self.name_entry = tk.Entry(
            self,
            font=("Arial", 14),
            width=25,
            justify="center"
        )
        self.name_entry.pack(pady=10)


        # Inline validation message
        self.error_label = tk.Label(
            self,
            text="",
            font=("Arial", 11),
            bg="#172033",
            fg="#FF6B6B"
        )
        self.error_label.pack(pady=3)


        # Difficulty
        difficulty_label = tk.Label(
            self,
            text="Choose difficulty",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        difficulty_label.pack(pady=(25, 15))


        self.difficulty_var = tk.StringVar(
            master=self,
            value="Easy"
        )


        difficulties = [
            ("Easy", "3 × 4  (6 pairs)"),
            ("Medium", "4 × 4  (8 pairs)"),
            ("Hard", "4 × 6  (12 pairs)")
        ]


        for difficulty, description in difficulties:

            radio_button = tk.Radiobutton(
                self,
                text=f"{difficulty} - {description}",
                variable=self.difficulty_var,
                value=difficulty,
                font=("Arial", 13),
                bg="#172033",
                fg="#FFFFFF",
                selectcolor="#3949AB",
                activebackground="#172033",
                activeforeground="#FFFFFF",
                cursor="hand2"
            )

            radio_button.pack(pady=6)


        # Buttons
        tk.Button(
            self,
            text="Start Game",
            command=self.start_game,
            font=("Arial", 14, "bold"),
            bg="#5265E8",
            fg="#FFFFFF",
            activebackground="#3949AB",
            activeforeground="#FFFFFF",
            width=20,
            height=2,
            bd=0,
            cursor="hand2"
        ).pack(pady=(35, 10))


        tk.Button(
            self,
            text="Back to Main Menu",
            command=self.app.show_main_menu,
            font=("Arial", 12),
            bg="#344054",
            fg="#FFFFFF",
            activebackground="#475467",
            activeforeground="#FFFFFF",
            width=20,
            height=2,
            bd=0,
            cursor="hand2"
        ).pack(pady=8)


        self.name_entry.focus_set()


    def start_game(self):

        player_name = self.name_entry.get().strip()

        difficulty = self.difficulty_var.get()

        if not player_name:

            self.error_label.config(
                text="Please enter your name before starting."
            )

            self.name_entry.focus_set()

            return


        # Clear any previous error
        self.error_label.config(text="")

        self.app.start_game(player_name, difficulty)
