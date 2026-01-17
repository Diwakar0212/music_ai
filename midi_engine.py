# midi_engine.py

import pretty_midi

CHORD_NOTES = {
    "Dm": [62, 65, 69],
    "Bb": [58, 62, 65],
    "F": [53, 57, 60],
    "C": [48, 52, 55],
}

def add_bass_notes(bass, chord, start, duration, style):
    root = CHORD_NOTES[chord][0] - 12

    if style == "root":
        bass.notes.append(
            pretty_midi.Note(90, root, start, start + duration)
        )

    elif style == "pulse":
        step = duration / 4
        for i in range(4):
            bass.notes.append(
                pretty_midi.Note(
                    85,
                    root,
                    start + i * step,
                    start + i * step + step * 0.8
                )
            )

    elif style == "walk":
        step = duration / 4
        pitches = [root, root + 2, root + 4, root + 2]
        for i, pitch in enumerate(pitches):
            bass.notes.append(
                pretty_midi.Note(
                    85,
                    pitch,
                    start + i * step,
                    start + (i + 1) * step
                )
            )


def create_midi(state, filename="output.mid"):
    midi = pretty_midi.PrettyMIDI(initial_tempo=state.tempo)

    piano = pretty_midi.Instrument(program=0)
    bass = pretty_midi.Instrument(program=32)

    time = 0.0
    duration = 2.0

    for chord in state.chords:
        for note in CHORD_NOTES[chord]:
            piano.notes.append(
                pretty_midi.Note(
                    velocity=80,
                    pitch=note,
                    start=time,
                    end=time + duration
                )
            )

        add_bass_notes(bass, chord, time, duration, state.bass_style)
        time += duration

    midi.instruments.append(piano)
    midi.instruments.append(bass)

    midi.write(filename)
