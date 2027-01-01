
import tkinter as tk

from game.game_controller import GameController
from gui.main_menu import MainMenuScreen
from gui.setup_screen import SetupScreen
from gui.game_screen import GameScreen
from gui.results_screen import ResultsScreen
from gui.leaderboard_screen import LeaderboardScreen
from gui.instructions_screen import InstructionsScreen


class MemoryGameApp:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Memory Match")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#172033")

        self.controller = GameController()
        
        self.current_screen = None


        self.show_main_menu()


    def clear_screen(self):

        if self.current_screen is not None:

            if hasattr(self.current_screen, "cancel_pending_jobs"):
                self.current_screen.cancel_pending_jobs()

            self.current_screen.destroy()

            self.current_screen = None


    def show_main_menu(self):

        self.clear_screen()

        screen = MainMenuScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen

    def show_setup_screen(self):

        self.clear_screen()

        screen = SetupScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen

    def start_game(self, player_name, difficulty):

        self.controller.start_new_game(
            player_name,
            difficulty
        )

        self.show_game_screen()


    def show_game_screen(self):

        self.clear_screen()

        screen = GameScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen


    def restart_game(self):

        self.controller.reset_game()

        self.show_game_screen()


    def return_to_menu(self):

        self.show_main_menu()


    def run(self):

        self.root.mainloop()


    def show_leaderboard_screen(self):
        self.clear_screen()

        screen = LeaderboardScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen


    def show_instructions_screen(self):
        self.clear_screen()

        screen = InstructionsScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen

    def show_results_screen(self):

        self.clear_screen()

        screen = ResultsScreen(self.root, self)

        screen.pack(fill="both", expand=True)

        self.current_screen = screen