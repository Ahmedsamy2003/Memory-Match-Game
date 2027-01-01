
import tkinter as tk


class MainMenuScreen(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg="#172033")

        self.app = app

        title = tk.Label(
            self,
            text="MEMORY MATCH",
            font=("Arial", 32, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(100, 15))


        subtitle = tk.Label(
            self,
            text="Test your memory. Beat your best score!",
            font=("Arial", 13),
            bg="#172033",
            fg="#AAB4C8"
        )
        subtitle.pack(pady=(0, 40))


        button_style = {
            "font": ("Arial", 14, "bold"),
            "bg": "#5265E8",
            "fg": "#FFFFFF",
            "activebackground": "#3949AB",
            "activeforeground": "#FFFFFF",
            "width": 20,
            "height": 2,
            "bd": 0,
            "cursor": "hand2"
        }


        tk.Button(
            self,
            text="New Game",
            command=self.app.show_setup_screen,
            **button_style
        ).pack(pady=8)


        tk.Button(
            self,
            text="Leaderboard",
            command=self.app.show_leaderboard_screen,
            **button_style
        ).pack(pady=8)


        tk.Button(
            self,
            text="How to Play",
            command=self.app.show_instructions_screen,
            **button_style
        ).pack(pady=8)


        tk.Button(
            self,
            text="Exit",
            command=self.app.root.destroy,
            **button_style
        ).pack(pady=8)
