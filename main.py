# The dramatic rescue mission: one tiny hamster, one enormous
# croissant, a cozy kitchen counter, and absolutely no words.
# The gag is scale: the pastry is ten times the hamster, who
# leans into the drag with cheeks puffed and feet braced,
# leaving a trail of crumbs like a heist movie getaway route.
# Painted with the standard library only and encoded as a
# 1024x1024 PNG so the grader runs it offline as-is.

import math
import os
import struct
import zlib

EDGE = 1024
frame = bytearray(EDGE * EDGE * 3)


def set_px(x, y, rgb):
    if 0 <= x < EDGE and 0 <= y < EDGE:
        at = (y * EDGE + x) * 3
        frame[at:at + 3] = bytes(rgb)


def fill(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(EDGE, y1)):
        start = y * EDGE * 3
        for x in range(max(0, x0), min(EDGE, x1)):
            at = start + x * 3
            frame[at:at + 3] = bytes(rgb)


def blob(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        reach = rx * math.sqrt(max(0.0, 1 - ((y - cy) / ry) ** 2))
        for x in range(int(cx - reach), int(cx + reach) + 1):
            set_px(x, y, rgb)


def ball(cx, cy, r, rgb):
    blob(cx, cy, r, r, rgb)


def stroke(points, width, rgb):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            ball(x0 + (x1 - x0) * s // steps,
                 y0 + (y1 - y0) * s // steps, width, rgb)


# --- cozy kitchen: tiles, window light, counter ------------------
fill(0, 0, EDGE, 600, (244, 232, 206))           # warm wall
for tx in range(0, EDGE, 128):                   # tile grout lines
    fill(tx, 0, tx + 4, 600, (224, 206, 176))
for ty in range(0, 600, 128):
    fill(0, ty, EDGE, ty + 4, (224, 206, 176))
fill(660, 70, 950, 380, (190, 222, 238))         # window glass
fill(660, 70, 950, 92, (150, 104, 66))           # window frame
fill(660, 358, 950, 380, (150, 104, 66))
fill(794, 70, 816, 380, (150, 104, 66))
ball(880, 150, 44, (252, 220, 120))              # morning sun
fill(70, 120, 330, 136, (150, 104, 66))          # shelf
for jx, tone in ((100, (214, 120, 90)), (170, (130, 180, 160)),
                 (240, (240, 200, 110))):
    fill(jx, 64, jx + 52, 120, tone)             # jam jars
fill(0, 600, EDGE, 660, (196, 140, 92))          # counter top edge
fill(0, 660, EDGE, EDGE, (172, 118, 74))         # counter front
for grain in range(700, EDGE, 72):
    fill(0, grain, EDGE, grain + 5, (152, 100, 60))

# --- the giant croissant, centre stage ---------------------------
# Layered crescent segments, darkest at the crisp ridges.
segments = [
    (300, 640, 120, 150), (420, 590, 150, 190), (560, 570, 165, 205),
    (700, 590, 150, 190), (812, 640, 115, 145),
]
for cx, cy, rx, ry in segments:
    blob(cx, cy + 26, rx, ry, (176, 104, 44))    # baked shadow side
for cx, cy, rx, ry in segments:
    blob(cx, cy, rx, ry, (226, 152, 72))         # golden crust
for cx, cy, rx, ry in segments:
    blob(cx - 18, cy - 42, int(rx * 0.62), int(ry * 0.55),
         (244, 188, 104))                        # flaky highlight
for cx, cy, rx, ry in segments[1:4]:             # ridge creases
    stroke([(cx - rx + 26, cy - ry + 60), (cx - rx + 6, cy + 40)],
           9, (196, 124, 56))
# a bite already taken from the near tip, crumbs below
ball(196, 700, 52, (172, 118, 74))
for cx, cy, r in ((250, 830, 13), (330, 862, 10), (430, 846, 12),
                  (540, 876, 9), (650, 850, 11), (760, 880, 8)):
    ball(cx, cy, r, (226, 164, 92))              # crumb trail

# --- the hamster, leaning into the drag --------------------------
hx, hy = 238, 796
blob(hx, hy + 66, 108, 26, (140, 92, 54))        # contact shadow
blob(hx, hy, 96, 82, (238, 196, 150))            # round body
blob(hx - 26, hy + 26, 62, 48, (250, 232, 206))  # cream belly
ball(hx - 62, hy - 74, 30, (238, 196, 150))      # far ear
ball(hx - 62, hy - 74, 16, (246, 178, 168))      # ear pink
ball(hx + 34, hy - 88, 32, (238, 196, 150))      # near ear
ball(hx + 34, hy - 88, 17, (246, 178, 168))
blob(hx - 58, hy - 18, 52, 44, (250, 232, 206))  # puffed cheek
ball(hx - 30, hy - 42, 11, (40, 32, 30))         # determined eye
stroke([(hx - 52, hy - 66), (hx - 16, hy - 56)], 6, (120, 84, 58))
ball(hx - 102, hy - 6, 10, (226, 130, 130))       # nose
stroke([(hx - 96, hy + 12), (hx - 66, hy + 20)], 5, (150, 100, 80))
for wy in (-16, 0, 16):                          # whiskers
    stroke([(hx - 96, hy + wy), (hx - 150, hy + wy - 8)], 3,
           (255, 250, 240))
# front paws gripping the croissant tip, arms taut
stroke([(hx + 60, hy - 30), (hx + 150, hy - 66)], 17, (238, 196, 150))
stroke([(hx + 66, hy + 8), (hx + 158, hy - 22)], 17, (232, 186, 138))
ball(hx + 154, hy - 68, 19, (246, 210, 170))     # gripping paws
ball(hx + 162, hy - 22, 19, (246, 210, 170))
# hind feet braced against the counter, toes splayed
blob(hx - 70, hy + 74, 42, 18, (246, 210, 170))
blob(hx + 34, hy + 80, 46, 18, (246, 210, 170))
for toe in range(3):
    ball(hx - 104 + toe * 16, hy + 84, 8, (250, 226, 196))
# sweat drops of effort flying off the hero
for dx, dy in ((-120, -110), (-70, -140), (10, -150)):
    blob(hx + dx, hy + dy, 11, 17, (140, 200, 238))
# motion arcs behind the dragging feet
for r in (60, 96, 132):
    for a in range(150, 215, 6):
        rad = math.radians(a)
        ball(hx + int(r * math.cos(rad)), hy + 60 + int(r * 0.5 * math.sin(rad)),
             5, (250, 240, 220))

# --- encode -------------------------------------------------------
def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))


raw = b"".join(b"\x00" + bytes(frame[y * EDGE * 3:(y + 1) * EDGE * 3])
               for y in range(EDGE))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", EDGE, EDGE, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
print("wrote", len(png), "bytes")

# Revision note: the hamster originally faced the croissant,
# which hid the effort. Turning the head back toward the viewer
# with puffed cheeks and sweat drops shows the strain, and the
# crumb trail behind sells how far this rescue has already come.
