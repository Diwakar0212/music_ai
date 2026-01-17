# music_rules.py

from teaching import explain_bass, explain_chord_change, explain_tempo

def make_less_sad(state):
    # simple emotional resolution
    state.chords[-1] = "F"
    return explain_chord_change()


def make_bass_more_interesting(state):
    if state.bass_style == "root":
        state.bass_style = "pulse"
    elif state.bass_style == "pulse":
        state.bass_style = "walk"

    return explain_bass(state.bass_style)


def increase_tempo(state):
    state.tempo += 8
    return explain_tempo()
