from wcons import *
import tkinter as tk
import winsound
import threading
import time
import sys

start_time = time.time()
threading.Thread(target=lambda: winsound.PlaySound("lifetime.wav", winsound.SND_FILENAME), daemon=True).start()
subtitles = [
    #w1
    [
        (0.220, "Tangled "),
        (1.460, "with "),
        (2.340, "ano"),
        (2.700, "ther's "),
        (3.200, "eyes")
    ],
    #w2
    [
        (5.900, "Never "),
        (6.260, "mind, "),
        (7.100, "you "),
        (7.460, "were "),
        (7.700, "never "),
        (8.340, "mine")
    ],
    #w3
    [
        (10.760, "Glimpse "),
        (11.280, "of "),
        (11.520, "me "),
        (12.080, "in "),
        (12.520, "you")
    ],
    #w4
    [
        (13.760, "Oh "),
        (14.080, "you "),
        (14.680, "were "),
        (15.080, "a "),
        (15.400, "good "),
        (15.980, "dream")
    ],
    #w5
    [
        (17.720, "Smoke "),
        (18.800, "n "),
        (19.040, "ashes "),
        (19.560, "from "),
        (20.040, "these "),
        (20.380, "letters "),
        (20.960, "im "),
        (21.400, "burning")
    ],
    #w6
    [
        (22.440, "No "),
        (22.900, "fairy "),
        (23.380, "tale "),
        (23.940, "ending, "),
        (24.500, "if "),
        (25.000, "there's "),
        (25.430, "was "),
        (25.760, "no "),
        (26.000, "beginning")
    ],
    #w7
    [
        (28.000, "Is "),
        (28.620, "it "),
        (29.000, "even "),
        (29.700, "worth "),
        (30.240, "it "),
        (30.500, "to "),
        (30.840, "reminisce?")
    ],
    #w8
    [
        (32.120, "How "),
        (32.720, "to "),
        (32.900, "grieve "),
        (33.380, "for "),
        (33.760, "a "),
        (34.020, "love "),
        (34.600, "that "),
        (34.900, "did "),
        (35.240, "not "),
        (35.620, "even "),
        (36.220, "exi"),
        (36.270, "i"),
        (36.320, "i"),
        (36.370, "i"),
        (36.420, "i"),
        (36.470, "i"),
        (36.520, "i"),
        (36.570, "i"),
        (36.620, "i"),
        (36.670, "i"),
        (36.720, "i"),
        (36.770, "i"),
        (36.820, "i"),
        (36.870, "i"),
        (36.920, "i"),
        (36.970, "i"),
        (37.020, "i"),
        (37.070, "i"),
        (37.120, "i"),
        (37.170, "i"),
        (37.220, "s"),
        (37.270, "t"),
        (37.320, "!"),
        (37.370, "!"),
        (37.420, "!"),
        (37.470, "!"),
        (37.520, "!"),
    ],
    #w9
    [
        (39.660, "Was"),
        (39.920, "there"),
        (40.280, "a...")
    ]
]

windows= []

def run_w1():
    w = BaseWindow(root)
    windows.append(w)
    lyrics = subtitles[0]
    lyrics_offset = 0.2
    next_lyric = subtitles[1][0]
    window_popup_offset = lyrics_offset + 0.80
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w2)
    
def run_w2():
    w = BaseWindow(root)
    windows.append(w)
    lyrics = subtitles[1]
    lyrics_offset = 0.3
    next_lyric = subtitles[2][0]
    window_popup_offset = lyrics_offset + 0.60
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w3)

def run_w3():
    w = BaseWindow(root)
    windows.append(w)
    lyrics = subtitles[2]
    lyrics_offset = 0.3
    next_lyric = subtitles[3][0]
    window_popup_offset = lyrics_offset + 0.60
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w4)
    

def run_w4():
    w = BaseWindow(root)
    windows.append(w)
    lyrics = subtitles[3]
    lyrics_offset = 0.30
    next_lyric = subtitles[4][0]
    window_popup_offset = lyrics_offset + 0.50
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w5)

def run_w5():
    w = BaseWindow(root)
    windows.append(w)
    lyrics = subtitles[4]
    lyrics_offset = 0.37
    next_lyric = subtitles[5][0]
    window_popup_offset = lyrics_offset + 0.43
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(200, flash_all)
    for i, prev_w in enumerate(windows):
        root.after(50 + (i * 10), prev_w.shake)
    root.after(50, w.shake)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w6)

def run_w6():
    w = BaseWindow(root)
    w.config(bg=current_bg)
    w.label.config(bg=current_bg, fg="white" if current_bg == "black" else "black")
    windows.append(w)
    lyrics = subtitles[5]
    lyrics_offset = 0.3
    next_lyric = subtitles[6][0]
    window_popup_offset = lyrics_offset + 0.50
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(50, w.shake)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w7)

def run_w7():
    w = BaseWindow(root)
    w.config(bg=current_bg)
    w.label.config(bg=current_bg, fg="white" if current_bg == "black" else "black")
    windows.append(w)
    lyrics = subtitles[6]
    lyrics_offset = 0.30
    next_lyric = subtitles[7][0]
    window_popup_offset = lyrics_offset + 0.35
    w.play_steps(lyrics, lyrics_offset,start_time)
    root.after(50, w.shake)
    root.after(int(w.window_popup_delay(next_lyric, start_time, window_popup_offset)), run_w8)
last = None
def run_w8():
    w = BlackFullScreenWindow(root)
    global last
    last = w
    lyrics = subtitles[7]
    lyrics_offset = 0.3
    w.play_steps(lyrics, lyrics_offset,start_time   )
    remaining_ms = max(0, int((start_time + subtitles[7][-1][0] - time.time()) * 1000))
    root.after(remaining_ms + 2000, delete_last)




def delete_all_windows():
    for w in windows:
        if w.winfo_exists():
            w.destroy()
    windows.clear()

def delete_last():
    global last
    if last.winfo_exists():
        last.destroy()
    last = None
    root.destroy()
    delete_all_windows()

current_bg = "white"
def flash_all(times=1000, interval=600):
    for w in windows:
        w.config(bg="white")
        w.label.config(bg="white", fg="black")
    root.after(interval, lambda: _flash_all(times, interval))

def _flash_all(times, interval):
    global current_bg
    current_bg = "black" if current_bg == "white" else "white"
    new_fg = "white" if current_bg == "black" else "black"
    for w in windows:
        if w.winfo_exists():
            w.config(bg=current_bg)
            w.label.config(bg=current_bg, fg=new_fg)
    if times > 0:
        root.after(interval, lambda: _flash_all(times - 1, interval))


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    run_w1()
    root.mainloop()
    sys.exit(0)