# Aleatoric Music Generator

**Name:** Chandu Somineni
**Odin ID:** chandus
**PSU I'D:** 964893705

## Description

This project generates aleatoric (randomly generated) music.

The program randomly selects a song structure, chord progressions, key, tempo, and melody notes. The melody is generated using sawtooth waves and can either be played directly through the speaker or saved as a WAV file.

## How to Run

Play the generated song:

```bash
python aleatoric.py
```

Generate a WAV file:

```bash
python aleatoric.py --output ALEATORIC.wav
```

## Output

The sample output is provided in `ALEATORIC.wav`.

## Notes

The implementation includes:

- Random song structure
- Random chord progression
- Random key
- Random tempo
- Sawtooth-wave melody generation
- WAV file export
