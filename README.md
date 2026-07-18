# Jarvis V2 — Voice Assistant 🎙️

A modular Python voice assistant with offline text-to-speech, AI integration, live weather, persistent task management, news, jokes, and a command parser — built as a complete redesign of V1.

**V1 was about understanding a voice assistant. V2 was about designing one.**

---

## What's New in V2

V1 followed the tutorial architecture and improved parts of it. V2 introduced new architecture, new modules, new APIs, new persistence, and design decisions that had nothing to do with the original tutorial.

- **Text-to-speech** — replaced `pyttsx3` (worked inconsistently after the first interaction) with Piper, a fully offline TTS engine that synthesizes WAV files and plays them with `winsound`
- **AI integration** — added Google Gemini as a fallback for any command that nothing else handles
- **Task management** — new JSON-based persistent to-do system with add, remove, complete, and show commands, creation and completion timestamps
- **Weather** — new OpenWeatherMap integration with stop-word removal to extract city name from natural speech
- **Time and date** — new `datetime` commands with natural speech formatting (no leading zeros, handles "00 minutes" edge case)
- **Jokes** — new `pyjokes` integration
- **News** — V1 printed headlines directly; V2 returns them as a list and speaks each one through the TTS engine
- **Command routing** — V1 handled everything in one file with chained if/elif; V2 has a dedicated `commands.py` and a `parser.py` for intent detection
- **Return values** — V1 functions printed output directly; V2 functions return messages and `commands.py` decides what to speak or log

---

## How to Use

```bash
pip install -r requirements.txt
python main.py
```

Before running, configure your own API keys:

- Google Gemini
- OpenWeatherMap
- NewsAPI

Jarvis also requires the **Piper Ryan High** voice model. Place both the `.onnx` and `.onnx.json` model files in the project directory before starting the assistant.

Say **"Jarvis"** to wake it up, then give a command. Built-in commands execute first — AI only handles commands that don't match any built-in functionality.

## Voice Model

Jarvis uses the **Piper TTS** voice `en_US-ryan-high`.

The actual model file (`en_US-ryan-high.onnx`) is **not included** in this repository because GitHub has a 100 MB file size limit.

### Setup

1. Download the `en_US-ryan-high.onnx` model from the official Piper voices repository.
2. Place it in the `voices` folder:

```text
voices/
├── en_US-ryan-high.onnx
├── en_US-ryan-high.onnx.json
```

After that, Jarvis will work normally.

**Commands:**
- `open <site>` — opens a website
- `play <query>` — plays the closest YouTube result via PyWhatKit
- `news` — reads today's top 5 headlines
- `joke` — tells a random joke
- `current time` — speaks the current time
- `today's date` — speaks today's date
- `weather in <city>` — fetches live weather from OpenWeatherMap
- `add <task>` / `remind me to <task>` — adds a task
- `show tasks` — reads all tasks and their status
- `show task <name>` — checks a specific task
- `delete <task>` — removes a task
- `complete <task>` — marks a task as done with timestamp
- `sleep` — shuts Jarvis down
- Anything else → falls back to Gemini AI

---

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Assistant loop, wake word detection, microphone input, AI fallback |
| `commands.py` | Routes recognized commands to the right function |
| `parser.py` | Intent detection using keyword matching against `INTENTS` dictionary |
| `tts.py` | Piper offline TTS — synthesizes WAV, plays with `winsound` |
| `ai.py` | Gemini API client — handles unknown commands |
| `weather.py` | OpenWeatherMap API — fetches temperature and description |
| `to_do.py` | Full task manager — add, remove, complete, show, timestamps |
| `news.py` | NewsAPI — returns top 5 headlines as a list |
| `jokes.py` | `pyjokes` wrapper — returns a random neutral joke |
| `siteslibrary.py` | Dictionary of site names to URLs |

---

## Concepts Used

| Concept | Where |
|---|---|
| Modular imports | Every feature in its own file, `commands.py` imports all |
| `return` vs `print` | Functions return messages; `commands.py` decides what to speak |
| JSON persistence | `tasks.json` — tasks survive after closing Jarvis |
| REST API integration | Gemini, OpenWeatherMap, NewsAPI |
| Intent detection | `parse()` matches command text against `INTENTS` keyword dictionary |
| Stop-word removal | `WEATHER_WORDS` list strips filler words to extract city name |
| `datetime` formatting | `strftime` with manual cleanup for natural speech (no leading zeros, "00 minutes" edge case) |
| `try/except` | File handling in `to_do.py`, API calls in `weather.py` |
| Offline TTS | Piper loads ONNX model, synthesizes WAV, plays with `winsound` |
| Tuple return values | `processcommand()` returns `(keep_running, handled)` — two pieces of state in one return |

---

## Design Decisions

**Built-in commands execute before AI.**
Gemini cannot reliably answer "what time is it" or "what's the weather" because it doesn't guarantee live internet access. Dedicated API calls handle time, weather, and news. Gemini only gets commands that nothing else could handle.

**Tasks stored in JSON, not memory.**
Tasks persist after closing Jarvis. A dictionary in RAM would reset every session.

**Functions return messages instead of printing.**
`to_do.py` functions return strings like `"task added"`. `commands.py` calls `speak()` on the result. This keeps data logic separate from output logic — the function doesn't need to know whether its result will be spoken, printed, or logged.

**Each feature gets its own module.**
`main.py` only handles the assistant loop and microphone input. Everything else lives in its own file. This made debugging significantly easier when multiple features were broken at the same time.

---

## What I Learned

- The difference between printing inside a function and returning a value — and why returning is almost always the right choice once a project has more than one output path
- How REST APIs work — request, response, JSON parsing, extracting specific fields
- JSON as persistent storage — reading, updating, and writing back without losing data
- Offline speech synthesis — loading an ONNX model, synthesizing WAV audio, playing it with `winsound`
- Prompt engineering for a voice context — instructing Gemini to avoid markdown, bullet points, and bold text since the output gets spoken, not displayed
- Stop-word removal as a parsing technique — stripping filler words from "what's the weather in Nashik" to extract just the city name
- `strftime` formatting quirks — leading zeros, "00 minutes" sounding unnatural in speech, 12-hour vs 24-hour formatting
- Debugging a multi-module project where the bug could be in any of ten files — learning to isolate by module rather than reading everything at once

---

## Known Limitations

- **Parser uses keyword matching** — fuzzy matching would be more reliable overall
- **Speech recognition accuracy** depends on microphone quality and Google's recognition service
- **Weather parsing is simple** — stop-word removal works for clean input but fails on unusual phrasing
- **API keys stored directly in files** — should be moved to environment variables or a config file
- **JSON loading and saving is repeated** across multiple functions in `to_do.py` — should be helper functions
- **Piper pronunciation quirks** — numbers like "00" are spoken as "zero zero" rather than naturally

---

## Planned Improvements (V3)

- Move API keys to environment variables or a config file
- Helper functions to reduce repeated JSON read/write in `to_do.py`
- Fuzzy matching for the parser
- Better error handling for failed API requests
- Logging system
- Cleaner architecture

---

## APIs Used

- Google Gemini — AI fallback for unknown commands
- OpenWeatherMap — live weather data
- NewsAPI — top headlines

---

## Development Notes

Unlike V1, V2 was not built by following a tutorial. New modules, architecture, APIs, and features were designed and implemented incrementally while learning Python. The JSON task system, command parser, Piper integration, and command routing architecture were built independently based on concepts learned throughout the project.

Used Claude and ChatGPT primarily for concept explanations, debugging discussions, and design feedback rather than generating complete implementations.

---

## Status

✅ Version 2 Complete

Current Features:

- Offline Voice Assistant
- Google Gemini Integration
- Offline Piper Text-to-Speech
- Weather
- News
- Jokes
- Time & Date
- Persistent JSON To-Do Manager

Next milestone: **Jarvis V3**
