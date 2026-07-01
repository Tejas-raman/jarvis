# Jarvis — Voice Assistant 🎙️

A Python voice assistant that listens for a wake word and responds to voice commands — opens websites, plays music, fetches news, and can be shut down with a spoken command.

---

## Origin

This project started from CodeWithHarry's Python course, where I learned the core architecture: speech recognition, wake word detection, browser automation, and offline text-to-speech. I'm not presenting the tutorial as entirely my own work — the base structure and concepts came from there. What follows is what I built on top of it once I understood how it worked.

---

## How to Use

```bash
python main.py
```

Say **"Jarvis"** to wake it up, then give a command:

- `open <site name>` — Opens a website (Google, YouTube, GitHub, LeetCode, etc.)
- `play <song name>` — Plays a song from the music library.
- `news` — Fetches and displays the top 5 news headlines.
  - Create a free API key from **NewsAPI**.
  - Replace `"API_KEY"` in `news.py` with your own API key.
- `sleep` — Shuts the assistant down.

---

## What Came From the Tutorial

- Overall voice assistant architecture (listen → recognize → process command)
- Speech recognition using `SpeechRecognition`
- Wake word detection ("Jarvis")
- Basic browser automation for opening sites
- `pyttsx3` for offline text-to-speech
- Initial idea of integrating an API (News API)

---

## What I Changed or Added

**Modularized the project** — split data out of `main.py` into separate files: `musiclibrary.py`, `siteslibrary.py`, and `news.py`. Keeps the main file focused on logic, not data.

**Fixed multi-word command parsing** — the tutorial version only read the second word of a command, so `open google` worked but `open chat gpt` didn't. I changed the parser to join everything after the command word:

```python
site = " ".join(C.split()[1:])
```

This means any multi-word site or song name works without writing a separate `if` for each one. This parser was designed after noticing the limitation of extracting only the second word from a spoken command.

**Added validation** — instead of crashing when a song or site isn't in the library, the program checks first and prints a message ("sorry, i dont know that site") instead of failing.

**Added a sleep command** — `processcommand()` returns `False` when it hears "sleep," which breaks the main loop and shuts the assistant down cleanly instead of requiring a manual interrupt.

**Added News API integration** — separate `news.py` module fetches and prints the top 5 headlines using the News API.

---

## Concepts Used

| Concept | Where |
|---|---|
| Speech recognition | `sr.Recognizer()`, `recognize_google()` |
| Modular imports | `musiclibrary`, `siteslibrary`, `news` as separate files |
| String parsing | Splitting and rejoining command text for multi-word matching |
| Dictionary lookups | Matching spoken site/song names to URLs |
| `try/except` | Wraps the listen-and-process loop so one bad input doesn't crash the assistant |
| API requests | `requests.get()` to the News API, parsing JSON response |
| `if __name__ == "__main__"` | Keeps the file importable as a module without auto-running |

---

## What I Learned

- How to break a single growing file into modules once it gets data-heavy — `main.py` stayed readable because the data moved out of it
- Why parsing only the second word of a command is a fragile pattern — joining the remaining words is more general and scales without extra `if` statements
- Validating before acting (checking a dictionary key exists) is better than letting the program crash and catching the exception after the fact
- Working with a real third-party API for the first time — handling the response, parsing JSON, and extracting just the fields I need

---

## Known Issue

`pyttsx3` speaks correctly on the first interaction but becomes unreliable on later calls, despite debugging. Rather than swap it out mid-version, I kept the tutorial's implementation for V1 and I'm documenting the issue here instead of hiding it. Planning to replace it with a more reliable solution in V2.

---

## Planned Future Updates (V2)

- A more reliable text-to-speech solution
- AI integration (exploring free, self-hosted, or affordable alternatives as I continue learning about AI APIs)
- Weather, date, and time commands
- Quotes and jokes
- Better, more flexible command parsing
- Smarter search functionality
- More API integrations as I learn

---

## Development Notes

Started from a tutorial, not from scratch. My focus was on understanding how each piece works, then improving the parts I could — the multi-word parser, modular file structure, input validation, and the sleep command are my own additions on top of the tutorial base. Used Claude and ChatGPT for concept explanations — not for writing the code.

---

## Status

✅ Version 1 complete — first voice assistant project, building toward an MS in AI/ML (Germany, 2027 intake).
