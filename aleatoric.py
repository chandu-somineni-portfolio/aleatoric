import numpy as np
import random
import argparse
from scipy.io.wavfile import write
import sounddevice as sd

SAMPLE_RATE = 48000

song_structures = [
    ["A", "A", "B", "B", "C", "C"],
    ["A", "B", "A", "B", "C", "D"],
    ["A", "B", "C", "D", "D", "D"]
]

progressions = [
    ["I", "IV", "ii", "V"],
    ["I", "vi", "ii", "V"],
    ["I", "iii", "IV", "iv"],
    ["I", "V", "ii", "V"],
    ["I", "vi", "IV", "V"],
    ["IV", "I", "vi", "IV"],
    ["I", "V", "vi", "I"],
    ["I", "IV", "iv", "I"],
    ["IV", "V", "I", "I"],
    ["vi", "IV", "I", "V"]
]

major_scale = [0, 2, 4, 5, 7, 9, 11]

def midi_to_freq(midi):
    return 440.0 * (2 ** ((midi - 69) / 12))

def sawtooth(freq, duration):
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
    wave = 2 * ((t * freq) % 1) - 1
    return 0.2 * wave

def build_song():
    tempo = random.randint(80, 160)

    beat_duration = 60 / tempo
    note_duration = beat_duration / 2

    key_root = random.randint(57, 69)  # A3-A4

    structure = random.choice(song_structures)

    chosen_progressions = random.sample(progressions, len(set(structure)))

    line_map = {}
    labels = sorted(set(structure))

    for label, prog in zip(labels, chosen_progressions):
        line_map[label] = prog

    song_audio = []

    chord_map = {
        "I": 0,
        "ii": 2,
        "iii": 4,
        "IV": 5,
        "V": 7,
        "vi": 9,
        "iv": 5
    }

    for section in structure:
        progression = line_map[section]

        for chord in progression:
            root = key_root + chord_map[chord]

            chord_notes = [
                root,
                root + 4,
                root + 7
            ]

            for _ in range(8):
                if random.random() < 0.8:
                    midi_note = random.choice(chord_notes)
                else:
                    midi_note = key_root + random.choice(major_scale)

                freq = midi_to_freq(midi_note)
                song_audio.append(sawtooth(freq, note_duration))

    audio = np.concatenate(song_audio)

    audio /= np.max(np.abs(audio))

    return audio

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=str)

    args = parser.parse_args()

    audio = build_song()

    if args.output:
        write(args.output, SAMPLE_RATE,
              (audio * 32767).astype(np.int16))
        print(f"Saved to {args.output}")
    else:
        sd.play(audio, SAMPLE_RATE)
        sd.wait()

if __name__ == "__main__":
    main()