# Analog and digital clock drawn full-screen with Metal using the built-in `scene` module.
# Rotate your device or resize the window and the dial scales to fit. Tap × to close.
from datetime import datetime
import math

from scene import Circle, Group, Label, Line, Scene, run


class ClockScene(Scene):
    def setup(self):
        self.face = Group()
        self.add(self.face)
        self.build_face(*self.size)

    def resize(self, width, height):
        self.build_face(width, height)

    def build_face(self, width, height):
        self.face.clear()
        cx, cy = width / 2, height / 2
        self.dial_center = (cx, cy)
        self.radius = min(width, height) * 0.36

        self.face.add(Circle(self.radius, position=(cx, cy),
                             fill="#151c2c", stroke="#4d96ff", stroke_width=3))

        for i in range(60):
            angle = math.radians(i * 6 - 90)
            is_hour = i % 5 == 0
            outer = self.radius * 0.92
            inner = self.radius * (0.80 if is_hour else 0.87)
            start = (cx + math.cos(angle) * inner, cy + math.sin(angle) * inner)
            end = (cx + math.cos(angle) * outer, cy + math.sin(angle) * outer)
            self.face.add(Line(start, end,
                               width=3.0 if is_hour else 1.2,
                               color="#f0f4f8" if is_hour else "#64748b"))

        for hour in range(1, 13):
            angle = math.radians(hour * 30 - 90)
            dist = self.radius * 0.68
            self.face.add(Label(str(hour),
                                position=(cx + math.cos(angle) * dist,
                                          cy + math.sin(angle) * dist),
                                size=max(14, int(self.radius * 0.13)),
                                color="#cbd5e1",
                                alignment="center"))

        self.hour_hand = Line((cx, cy), (cx, cy), width=6, color="#f8fafc")
        self.minute_hand = Line((cx, cy), (cx, cy), width=4, color="#93c5fd")
        self.second_hand = Line((cx, cy), (cx, cy), width=2, color="#f97316")
        self.face.add(self.hour_hand)
        self.face.add(self.minute_hand)
        self.face.add(self.second_hand)
        self.face.add(Circle(7, position=(cx, cy), fill="#f97316"))

        self.digital = Label("", position=(cx, cy + self.radius + 36),
                             size=24, color="#e2e8f0", alignment="center")
        self.face.add(self.digital)
        self.update_hands()

    def update(self, dt):
        self.update_hands()

    def update_hands(self):
        now = datetime.now()
        cx, cy = self.dial_center
        r = self.radius

        sec = now.second + now.microsecond / 1_000_000
        minute = now.minute + sec / 60
        hour = (now.hour % 12) + minute / 60

        def point(fraction, length):
            angle = fraction * 2 * math.pi - math.pi / 2
            return (cx + math.cos(angle) * length, cy + math.sin(angle) * length)

        self.hour_hand.start = (cx, cy)
        self.hour_hand.end = point(hour / 12, r * 0.48)
        self.minute_hand.start = (cx, cy)
        self.minute_hand.end = point(minute / 60, r * 0.72)
        self.second_hand.start = point(sec / 60 + 0.5, r * 0.14)
        self.second_hand.end = point(sec / 60, r * 0.80)
        self.digital.text = now.strftime("%H:%M:%S")


run(ClockScene, title="Clock", background="#0b1120")
