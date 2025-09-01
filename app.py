import tkinter as tk
from tkinter import messagebox
from intro_scene import IntroScene
from screens.home_screen import HomeScreen
from screens.browse_screen import BrowseScreen
from screens.faq_screen import FAQScreen
from screens.login_screen import LoginScreen
from screens.signup_screen import SignupScreen
from screens.bookings_screen import BookingsScreen
from screens.details_screen import DetailsScreen
from screens.payment_screen import PaymentScreen

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("IronSteed")
        self.geometry("1100x700")
        self.resizable(False, False)

        self.logged_in: bool = False
        self.current_user: str | None = None
        self.current_user_email: str | None = None

        self.home_screen = HomeScreen(self, self)
        self.browse_screen = BrowseScreen(self, self)
        self.faq_screen = FAQScreen(self, self)
        self.login_screen = LoginScreen(self, self)
        self.signup_screen = SignupScreen(self, self)
        self.bookings_screen = BookingsScreen(self, self)

        for s in (
            self.home_screen, self.browse_screen, self.faq_screen,
            self.login_screen, self.signup_screen, self.bookings_screen
        ):
            s.place(relwidth=1, relheight=1)
            s.lower()

        self._details_screen = None
        self._payment_screen = None

        self.intro_scene = IntroScene(self, self.show_home_screen)
        self.intro_scene.place(relwidth=1, relheight=1)

    #all the screens (ALL OF THEM)
    def _raise(self, frame: tk.Frame):
        if hasattr(self, 'intro_scene') and self.intro_scene:
            self.intro_scene.destroy()
            self.intro_scene = None
        frame.tkraise()

    def show_home_screen(self):
        self._raise(self.home_screen)

    def show_browse_screen(self):
        if not self.logged_in:
            messagebox.showwarning("Login Required", "You must be logged in to browse cars.")
            return
        self._raise(self.browse_screen)

    def show_faq_screen(self):
        self._raise(self.faq_screen)

    def show_login_screen(self):
        self._raise(self.login_screen)

    def show_signup_screen(self):
        self._raise(self.signup_screen)

    def show_bookings_screen(self):
        if not self.logged_in:
            messagebox.showwarning("Login Required", "You must be logged in to view bookings.")
            return
        self.bookings_screen.reload()
        self._raise(self.bookings_screen)

    def show_details_screen(self, car_name: str):
        if self._details_screen is not None:
            self._details_screen.destroy()
        self._details_screen = DetailsScreen(self, self, car_name)
        self._details_screen.place(relwidth=1, relheight=1)
        self._raise(self._details_screen)

    def show_payment_screen(self, user_email: str | None = None):
        if self._payment_screen is not None:
            self._payment_screen.destroy()
        self._payment_screen = PaymentScreen(self, self, user_email)
        self._payment_screen.place(relwidth=1, relheight=1)
        self._raise(self._payment_screen)

    def logout(self):
        self.logged_in = False
        self.current_user = None
        self.current_user_email = None
        messagebox.showinfo("Logged Out", "You have been logged out successfully.")
        self.show_home_screen()

if __name__ == "__main__":
    App().mainloop()
