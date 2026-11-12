# GPU particles using `scene.ParticleEmitter` (Metal instanced rendering).
# A steady fountain glows from the bottom; tap anywhere to trigger a burst of sparks. Tap × to close.
from scene import Label, ParticleEmitter, Scene, run


class ParticleShow(Scene):
    def setup(self):
        width, height = self.size
        self.add(Label("Tap anywhere for sparks",
                       position=(width / 2, 56), size=20, color="#e2e8f0", alignment="center"))

        self.fountain = ParticleEmitter(
            position=(width / 2, height * 0.82),
            rate=180,
            max_particles=2500,
            speed=(220, 420),
            direction=-90,
            spread=28,
            gravity=(0, 320),
            lifetime=(1.4, 2.6),
            colors=["#38bdf8", "#818cf8", "#c084fc", "#f472b6"],
            size=(4, 10),
            size_over_life=(1.0, 0.1),
            opacity_over_life=(0.95, 0.0),
            blend="additive",
        )
        self.add(self.fountain)

        self.burst = ParticleEmitter(
            position=(width / 2, height / 2),
            rate=0,
            max_particles=2000,
            speed=(120, 380),
            direction=0,
            spread=360,
            gravity=(0, 260),
            lifetime=(0.7, 1.5),
            colors=["#fde047", "#fb923c", "#f43f5e", "#ffffff"],
            size=(4, 11),
            size_over_life=(1.1, 0.05),
            opacity_over_life=(1.0, 0.0),
            blend="additive",
        )
        self.add(self.burst)

    def resize(self, width, height):
        self.fountain.position = (width / 2, height * 0.82)

    def touch_began(self, touch):
        self.burst.position = touch.position
        self.burst.emit(120)


run(ParticleShow, title="GPU Particles", background="#060814")
