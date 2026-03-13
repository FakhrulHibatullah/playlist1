import time
import sys

def tulis(teks, durasi):
    delay = durasi / len(teks)

    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(delay)

    print()

lirik = [
    ("Semua kata yang terucap", 3),
    ("Semua tertuju padamu", 4),
    ("oh oh", 2),
    ("Semua arah yang ku tempuh", 2),
    ("Semua tertuju padamu", 6),
    ("ho uh wo", 2)
]

print("\nMemulai lirik...\n")

for teks, durasi in lirik:
    tulis(teks, durasi)
    time.sleep(0.3)

print("\nSelesai\n")