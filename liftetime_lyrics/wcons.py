import tkinter as tk
import time
import random

class PinkWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.geometry("400x400")

        self.attributes("-topmost", True)

        self.config(bg="hot pink")

        self.text_var = tk.StringVar()
        self.label = tk.Label(self, textvariable=self.text_var, fg="black", font=("Arial", 53), bg="hot pink", wraplength=435)
        self.label.pack()

class BaseWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)

        self.attributes("-topmost", True)

        self.config(bg="white")

        self.text_var = tk.StringVar()
        self.label = tk.Label(self, textvariable=self.text_var, fg="black", font=("Arial", 47), bg="white", wraplength="360", anchor="w", justify="left")
        self.label.pack(fill="x", padx=20)

        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        
        margin = 100
        x = random.randint(margin, screen_w - 450 - margin)
        y = random.randint(margin, screen_h - 450 - margin)
        self.geometry(f"400x400+{x}+{y}")

    def play_steps(self, lyric, offset, start):
        phrase = ""
        for timestamp, word in lyric:
            delay = max(0, ((timestamp - offset) - (time.time() - start)) * 1000)
            phrase += word
            self.after(int(delay), lambda t=phrase: self.text_var.set(t))
    
    def window_popup_delay(self, next_lyric, start, offset):
        return max(0, (next_lyric[0] - (time.time() - start)) * 1000 - (offset*1000))
    
    def shake(self, times=2000, interval=50):
        orig_x = self.winfo_x()
        orig_y = self.winfo_y()
        self._shake(orig_x, orig_y, times, interval)

    def _shake(self, orig_x, orig_y, times, interval):
        if times > 0:
            x_offset = 3 if times % 2 == 0 else -3
            y_offset = 3 if times % 2 == 0 else -3
            self.geometry(f"+{orig_x + x_offset}+{orig_y + y_offset}")
            self.after(interval, lambda: self._shake(orig_x, orig_y, times - 1, interval))
        else:
            self.geometry(f"+{orig_x}+{orig_y}")



class BlackFullScreenWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)

        self.attributes("-fullscreen", True)
        self.attributes("-topmost", True)

        self.config(bg="black")

        self.text_var = tk.StringVar()
        self.label = tk.Label(self, textvariable=self.text_var, fg="white", font=("Arial", 170), bg="black", wraplength="1800", anchor="w", justify="left")
        self.label.pack(padx=20, fill="x")

    def play_steps(self, lyric, offset, start):
        phrase = ""
        for timestamp, word in lyric:
            delay = max(0, ((timestamp - offset) - (time.time() - start)) * 1000)
            phrase += word
            self.after(int(delay), lambda t=phrase: self.text_var.set(t))

    def window_popup_delay(self, next_lyric, start, offset):
        return max(0, (next_lyric[0] - (time.time() - start)) * 1000 - (offset*1000))
            
