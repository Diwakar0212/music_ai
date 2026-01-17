# 🎵 Interactive Music Assistant

An AI-powered music learning tool that generates MIDI files and teaches you music theory through interactive feedback.

## Features

- **Interactive Feedback Loop**: Give natural language feedback about the music
- **Real-time MIDI Generation**: Creates DAW-ready MIDI files
- **Educational Explanations**: Learn music theory with every change
- **Rule-based Decisions**: Transparent, ethical AI that explains its reasoning

## Installation

```bash
pip install pretty_midi
```

## Usage

```bash
python app.py
```

### How It Works

1. Run the app - it generates an initial MIDI file (`output.mid`)
2. Give feedback like:
   - "too sad"
   - "bass is boring"
   - "too slow"
3. The app updates the music and explains the musical changes
4. Import `output.mid` into your DAW (GarageBand, FL Studio, Ableton, Logic) to hear the result

## Project Structure

```
music_ai/
├── app.py              # Main interactive loop
├── music_state.py      # Song state management
├── chat_agent.py       # Feedback interpretation
├── music_rules.py      # Rule-based musical decisions
├── teaching.py         # Human-readable explanations
└── midi_engine.py      # MIDI file generation
```

## Educational Philosophy

This tool demonstrates **transparent AI** in music education:
- Rule-based decisions (no black box)
- Clear explanations for every change
- Focus on teaching music theory concepts
- Learn by hearing and understanding

## Requirements

- Python 3.7+
- pretty_midi

## License

MIT
