# Audio synthesis and mixing with the built-in `audio` module: plays a C-major arpeggio and
# exports the mixed chord to output/chime.wav without needing external sound files.
from pathlib import Path

import audio

here = Path(__file__).parent
info = audio.get_device_info()
print(f"Audio output sample rate: {info.get('sample_rate', 'unknown')} Hz")

notes = [
    ("C5", 523.25),
    ("E5", 659.25),
    ("G5", 783.99),
    ("C6", 1046.50),
]

tracks = []
for index, (name, hz) in enumerate(notes):
    sound = audio.tone(hz, duration=0.45, volume=0.35)
    tracks.append(audio.Track(sound, start=index * 0.18, volume=0.8, pan=-0.45 + index * 0.3))
    print(f"Prepared {name} ({hz:.2f} Hz)")

chime = audio.mix(tracks, tail=0.15)
print(f"Mixed chime: {chime.duration:.2f}s at {chime.sample_rate} Hz ({chime.channels} ch)")

channel = chime.play(volume=0.8)
channel.wait(timeout=3.0)

output = here / "output" / "chime.wav"
output.parent.mkdir(exist_ok=True)
audio.export(tracks, str(output), tail=0.15, overwrite=True)
audio.close()
print(f"Saved {output.relative_to(here)}")
