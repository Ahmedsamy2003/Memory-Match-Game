
import tkinter as tk


class InstructionsScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        self.build_screen()


    def build_screen(self):

        title = tk.Label(
            self,
            text="HOW TO PLAY",
            font=("Arial", 28, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(40, 25))


        instructions = [
            "1. Enter your name and choose a difficulty.",
            "2. Click on a card to reveal its value.",
            "3. Click another card to find its matching pair.",
            "4. Matching cards remain visible.",
            "5. Mismatched cards will be hidden automatically.",
            "6. Match all pairs to complete the game.",
            "7. Your timer starts when you reveal the first card.",
            "8. Your score depends on difficulty, attempts, and time.",
            "9. Your completed results are saved to the leaderboard."
        ]


        instructions_frame = tk.Frame(
            self,
            bg="#24304A",
            padx=30,
            pady=25
        )
        instructions_frame.pack(
            padx=60,
            pady=15,
            fill="x"
        )


        for instruction in instructions:

            label = tk.Label(
                instructions_frame,
                text=instruction,
                font=("Arial", 12),
                bg="#24304A",
                fg="#FFFFFF",
                anchor="w",
                justify="left"
            )

            label.pack(
                fill="x",
                pady=8
            )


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

        back_button.pack(pady=25)
