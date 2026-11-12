# Box2D physics playground using `scene`: colorful balls and blocks bounce down slanted shelves.
# Tap anywhere on the screen to drop another shape. Tap × to close.
import math
import random

from scene import Circle, Label, PhysicsBody, Rect, Scene, run

PALETTE = ["#f97316", "#38bdf8", "#a78bfa", "#34d399", "#fb7185", "#facc15"]


class PhysicsPlayground(Scene):
    def setup(self):
        self.rng = random.Random(42)
        self.shapes = []
        width, height = self.size
        self.physics_world.gravity = (0, 980)

        self.add_wall(width / 2, height - 20, width, 40)
        self.add_wall(12, height / 2, 24, height)
        self.add_wall(width - 12, height / 2, 24, height)

        self.add_wall(width * 0.32, height * 0.36, width * 0.42, 16, rotation=math.radians(14))
        self.add_wall(width * 0.68, height * 0.58, width * 0.42, 16, rotation=math.radians(-14))
        self.add_wall(width * 0.36, height * 0.78, width * 0.38, 16, rotation=math.radians(10))

        self.add(Label("Tap anywhere to drop shapes",
                       position=(width / 2, 54), size=20, color="#e2e8f0", alignment="center"))
        self.counter = Label("", position=(width / 2, 84), size=15, color="#94a3b8", alignment="center")
        self.add(self.counter)

        for i in range(6):
            self.spawn(width * (0.25 + 0.1 * i), 130 + (i % 2) * 35)

    def add_wall(self, x, y, width, height, rotation=0.0):
        wall = Rect(width, height, radius=6, position=(x, y), rotation=rotation, fill="#334155")
        wall.physics_body = PhysicsBody.rect(width, height, is_static=True, friction=0.35, restitution=0.35)
        self.add(wall)

    def spawn(self, x, y):
        color = self.rng.choice(PALETTE)
        if self.rng.random() < 0.65:
            radius = self.rng.randint(16, 28)
            node = Circle(radius, position=(x, y), fill=color)
            node.physics_body = PhysicsBody.circle(radius, restitution=0.65, friction=0.2, density=1.0)
        else:
            side = self.rng.randint(28, 44)
            node = Rect(side, side, radius=6, position=(x, y),
                        rotation=self.rng.uniform(0, math.pi), fill=color)
            node.physics_body = PhysicsBody.rect(side, side, restitution=0.45, friction=0.3, density=1.1)
        self.add(node)
        self.shapes.append(node)
        if len(self.shapes) > 60:
            oldest = self.shapes.pop(0)
            self.remove(oldest)
        self.counter.text = f"Bodies: {len(self.shapes)}"

    def touch_began(self, touch):
        x, y = touch.position
        self.spawn(x, y)


run(PhysicsPlayground, title="Physics Playground", background="#0f172a")
