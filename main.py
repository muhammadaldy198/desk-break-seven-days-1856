# A calm weekday reset, written out one small break at a time.
from pathlib import Path

TEXT = """Seven-Day Desk Breaks: no gear, 4min/day. Gentle; stop if pain/dizzy.
Mon 10:30: stretch shoulder rolls8+8, chest opener 20s; eye rest look 6m 20s; posture sit tall, chin level 30s; breathing in4/out6x5.
Tue 14:30: stretch squeeze blades 8, reach up15s/arm; eye rest palms over eyes 20s; posture hips back, sit tall 30s; breathing in4/out6x5.
Wed 10:30: stretch wrist circles6/way, finger spreads10; eye rest look 6m 20s; posture shoulders down 30s; breathing in4/out4x6.
Thu 15:00: stretch ankle pumps15, seated march20; eye rest look far 20s; posture stand holding desk 30s; breathing in4/out6x5.
Fri 10:30: stretch chest opener20sx2, side reach15s/side; eye rest palms over eyes 20s; posture shoulders back 30s; breathing in4/out6x5.
Sat 11:00: stretch heel raises10, hold desk, toe taps15/foot; eye rest look 6m 20s; posture stand tall 30s; breathing in4/out4x6.
Sun 16:00: stretch shoulder rolls 8/way, reach up15s/arm; eye rest look far 20s; posture sit tall 30s; breathing in4/out6x5.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
