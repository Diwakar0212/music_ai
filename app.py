# app.py

from music_state import MusicState
from chat_agent import interpret_feedback
from music_rules import (
    make_less_sad,
    make_bass_more_interesting,
    increase_tempo
)
from midi_engine import create_midi

state = MusicState()

print("\n🎵 Interactive Music Assistant")
print("Type feedback like:")
print("- 'too sad'")
print("- 'bass is boring'")
print("- 'too slow'")
print("Type 'exit' to quit\n")

create_midi(state)
print("🎼 Initial MIDI generated: output.mid")

while True:
    user = input("\nYour feedback: ")

    if user.lower() == "exit":
        break

    intent = interpret_feedback(user)

    if intent == "less_sad":
        explanation = make_less_sad(state)
    elif intent == "bass_boring":
        explanation = make_bass_more_interesting(state)
    elif intent == "faster":
        explanation = increase_tempo(state)
    else:
        print("🤔 I didn't understand that yet.")
        continue

    create_midi(state)
    print("\n🎼 Updated MIDI generated.")
    print("🧠 Explanation:", explanation)

print("\n👋 Session ended.")
