import customtkinter as ctk

from ..constants import APP_NAME
from ..utils.write_law import delete_cache
from .screens.dashboard import DashboardScreen


class App(ctk.CTk):
    """
    Application UI controller

    Displays:
        - Screens from the list

    Methods:
        show_frame(): Shows current screen of the app.
        quite_app(): Make all required functions before quit app.
    """

    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1024x768")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.container = ctk.CTkFrame(self)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self._init_screens()
        self.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.show_frame("DashboardScreen")

    def _init_screens(self):
        screens = [DashboardScreen]
        for Screen in screens:
            screen_name = Screen.__name__

            frame = Screen(parent=self.container)
            self.frames[screen_name] = frame
            frame.grid(
                row=0,
                column=0,
                sticky="nsew",
            )

    def show_frame(self, screen_name):
        frame = self.frames[screen_name]
        frame.tkraise()

    def quit_app(self):
        delete_cache()
        self.destroy()
