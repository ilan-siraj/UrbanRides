import customtkinter as ctk
import pygame
import os

class IntroScene(ctk.CTkFrame):
    def __init__(self, master, on_finish_callback):
        super().__init__(master)
        self.master = master
        self.on_finish = on_finish_callback
        self.place(relwidth=1, relheight=1)
        self.configure(fg_color="#2b2b2b")  # dark background

        # Play car start sound
        pygame.mixer.init()
        try:
            pygame.mixer.music.load(os.path.join("assets", "start.mp3"))
            pygame.mixer.music.play()
        except Exception as e:
            print("Error loading or playing start.mp3:", e)

        # Big centered UrbanRides label
        self.title_label = ctk.CTkLabel(
            self,
            text="UrbanRides",
            font=("Segoe UI", 72, "bold"),
            fg_color=None,
            text_color="white"
        )
        self.title_label.place(relx=0.5, rely=0.5, anchor="center")

        # Start fade-in after short delay
        self.after(300, self.fade_in)

    def fade_in(self):
        self.fade_alpha = 0.0
        self._fade_in_step()

    def _fade_in_step(self):
        if self.fade_alpha >= 1.0:
            self.after(1000, self.fade_out)
            return
        self.fade_alpha += 0.05
        self.master.wm_attributes('-alpha', self.fade_alpha)
        self.after(30, self._fade_in_step)

    def fade_out(self):
        self.fade_alpha = 1.0
        self._fade_out_step()

    def _fade_out_step(self):
        if self.fade_alpha <= 0.0:
            self.master.wm_attributes('-alpha', 1.0)  # restore opacity
            self.destroy()
            self.on_finish()
            return
        self.fade_alpha -= 0.05
        self.master.wm_attributes('-alpha', self.fade_alpha)
        self.after(30, self._fade_out_step)
