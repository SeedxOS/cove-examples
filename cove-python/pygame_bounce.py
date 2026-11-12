# pygame-ce mini-demo: bouncing orbs with synthesized bounce sounds (no asset files needed).
# Tap the screen to add another orb. Tap × in the top-right corner to close.
import array
import math
import random
import wave
from io import BytesIO

import pygame

COLORS = [(250, 204, 21), (56, 189, 248), (244, 114, 182), (52, 211, 153), (167, 139, 250)]


def make_blip(freq=520, duration=0.055, rate=22050):
    count = int(rate * duration)
    samples = array.array(
        "h",
        (int(10000 * (1 - n / count) * math.sin(2 * math.pi * freq * n / rate)) for n in range(count)),
    )
    buf = BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(samples.tobytes())
    buf.seek(0)
    return pygame.mixer.Sound(file=buf)


pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=1)
screen = pygame.display.set_mode((0, 0))
pygame.display.set_caption("Bouncing Orbs")
font = pygame.font.Font(None, 40)
clock = pygame.time.Clock()
blip = make_blip()
rng = random.Random(7)

width, height = screen.get_size()
orbs = [
    [width * 0.35, height * 0.4, 260.0, 210.0, 28, COLORS[0]],
    [width * 0.65, height * 0.5, -220.0, 250.0, 24, COLORS[1]],
    [width * 0.50, height * 0.3, 190.0, -240.0, 22, COLORS[2]],
]

running = True
while running:
    dt = clock.tick(60) / 1000.0
    width, height = screen.get_size()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            orbs.append([
                float(x), float(y),
                rng.choice([-1, 1]) * rng.uniform(160, 320),
                rng.choice([-1, 1]) * rng.uniform(160, 320),
                rng.randint(18, 32),
                rng.choice(COLORS),
            ])
            orbs = orbs[-24:]
            blip.play()

    screen.fill((15, 23, 42))
    for orb in orbs:
        orb[0] += orb[2] * dt
        orb[1] += orb[3] * dt
        r = orb[4]
        bounced = False
        if orb[0] < r or orb[0] > width - r:
            orb[0] = max(r, min(width - r, orb[0]))
            orb[2] = -orb[2]
            bounced = True
        if orb[1] < r or orb[1] > height - r:
            orb[1] = max(r, min(height - r, orb[1]))
            orb[3] = -orb[3]
            bounced = True
        if bounced:
            blip.play()
        pygame.draw.circle(screen, orb[5], (int(orb[0]), int(orb[1])), r)

    label = font.render(f"Tap to add orbs ({len(orbs)})", True, (226, 232, 240))
    screen.blit(label, (width // 2 - label.get_width() // 2, 48))
    pygame.display.flip()

pygame.quit()
