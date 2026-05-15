# minecraft-audio-to-noteblocks
Convert songs into playable Minecraft note block schematics using audio transcription and MIDI processing.

# Minecraft Audio → Noteblocks

Convert audio files into playable Minecraft note block structures.

This project aims to automatically transform songs (preferably instrumental tracks) into Minecraft-compatible music systems using note blocks, redstone timing, and generated schematics/datapacks.

---

## Features

### Current MVP Goals

- Audio → MIDI transcription
- MIDI note parsing
- Minecraft pitch mapping
- Note block timing conversion
- `.schem` generation
- Playable Minecraft music structures

---

## Planned Features

- Multiple instruments
- Drum/percussion support
- Smarter note selection
- Polyphony reduction
- Source separation
- Compact redstone layouts
- Web UI
- Datapack export
- Adaptive playback timing

---

## Demo

> Demo GIF/video coming soon.

### Example Pipeline

```text
song.wav
   ↓
audio transcription
   ↓
song.mid
   ↓
minecraft note mapping
   ↓
generated schematic
```

---

## Project Motivation

Minecraft note block songs are usually built manually or edited from MIDI files.

This project explores a more automated pipeline:

```text
Audio → Symbolic Music → Minecraft Arrangement
```

The long-term goal is to create a system capable of generating optimized Minecraft music covers directly from audio input.

---

## Tech Stack

### Audio Processing

- Python
- librosa
- basic-pitch
- pretty_midi

### Minecraft Integration

- mcschematic

### Development Tools

- uv
- pytest
- ruff
- black
- mypy

---

## Architecture

```text
Audio Layer
    ↓
MIDI Layer
    ↓
Minecraft Mapping Layer
    ↓
Schematic Generation
```

The project is intentionally modular so each stage can be improved independently.

---

## Repository Structure

```text
minecraft-audio-noteblocks/
│
├── src/
│   ├── audio/
│   ├── midi/
│   ├── minecraft/
│   ├── core/
│   └── config/
│
├── tests/
├── examples/
├── notebooks/
└── data/
```

---

## Installation

### Clone the Repository

```bash
git clone <repo-url>
cd minecraft-audio-noteblocks
```

### Install Dependencies

Using uv:

```bash
uv sync
```

Or with pip:

```bash
pip install -r requirements.txt
```

---

## Usage

Example workflow:

```bash
python src/main.py --input song.wav
```

Expected output:

```text
output/
├── song.mid
└── song.schem
```

---

## Current Development Status

This project is currently in early development.

### Current Milestone

```text
wav → midi → parsed notes
```

Future iterations will focus on:
- better timing accuracy,
- arrangement quality,
- Minecraft optimization.

---

## Roadmap

### V1 — MVP

- [ ] Audio transcription
- [ ] MIDI parser
- [ ] Pitch mapping
- [ ] Basic schematic export

### V2 — Improved Playback

- [ ] Multiple instruments
- [ ] Drum support
- [ ] Better timing quantization

### V3 — Smart Arrangement

- [ ] Source separation
- [ ] Automatic arrangement simplification
- [ ] Track prioritization

### V4 — Advanced Minecraft Optimization

- [ ] Compact redstone layouts
- [ ] Adaptive playback engine
- [ ] Datapack support

---

## Challenges

Some interesting technical challenges in this project include:

- audio transcription,
- symbolic music processing,
- note quantization,
- Minecraft pitch limitations,
- redstone timing optimization,
- polyphony reduction.

---

## Contributing

Contributions, ideas, and feedback are welcome.

If you'd like to contribute:

1. Fork the repository
2. Create a feature branch
3. Open a pull request

---

## License

MIT License

---

## Author

Created as a personal data science / audio processing / Minecraft engineering project.
