import time
import winsound
import threading


subtitles = [
    (0.220, "Tangled"),
    (1.460, "with"),
    (2.340, "ano"),
    (2.700, "ther's"),
    (6.260, "mind"),
    (7.100, "you"),
    (7.460, "were"),
    (7.700, "never"),
    (8.340, "mine"),
    (10.760, "Glimpse"),
    (11.280, "of"),
    (11.520, "me"),
    (12.080, "in"),
    (12.520, "you"),
    (13.760, "Oh"),
    (14.080, "you"),
    (14.680, "were"),
    (15.080, "a"),
    (15.400, "good"),
    (15.980, "dream"),
    (17.720, "Smoke"),
    (18.400, "and"),
    (19.040, "ashes"),
    (19.560, "from"),
    (20.040, "these"),
    (20.380, "letters"),
    (20.960, "im"),
    (21.400, "burning"),
    (22.440, "no"),
    (22.900, "fairy"),
    (23.380, "tale"),
    (23.940, "ending,"),
    (24.500, "if"),
    (25.000, "there's"),
    (25.430, "was"),
    (25.760, "no"),
    (26.000, "beginning"),
    (28.000, "Is"),
    (28.620, "it"),
    (29.000, "even"),
    (29.700, "worth"),
    (30.240, "it"),
    (30.500, "to"),
    (30.840, "reminisce"),
    (32.120, "how"),
    (32.720, "To"),
    (32.900, "grieve"),
    (33.380, "for"),
    (33.760, "a"),
    (34.020, "love"),
    (34.600, "that"),
    (34.900, "did"),
    (35.240, "not"),
    (35.620, "even"),
    (36.220, "exist"),
    (39.660, "Was"),
    (39.920, "there"),
    (40.280, "a..."),
]


offset = 0.3 

start_time = time.time()
threading.Thread(target=lambda: winsound.PlaySound("lifetime.wav", winsound.SND_FILENAME), daemon=True).start()

for timestamp, word in subtitles:
    wait = (timestamp - offset) - (time.time() - start_time)
    if wait > 0:
        time.sleep(wait)
    print(word)