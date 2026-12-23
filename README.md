# Рядом

A phone page that interprets a German conversation for a Russian (or Ukrainian) speaker and keeps a note per matter ("case"). One file, `index.html`, no build, no server.

- Microphone audio is cut into phrases at pauses. Each phrase goes to an audio-capable model through OpenRouter, which returns transcript and translation. The last notes of the same case go along as background.
- Cases, text and the API key stay in the phone's browser storage. The app saves no audio. Requests ask OpenRouter for zero data retention and no data collection.
- Setup on iPhone: open the page over HTTPS, add it to the Home Screen, open it from there, then connect OpenRouter ($10 limit prefilled).
- Local test: `python3 dev/serve.py`, then `http://localhost:8787/?dev` (uses the Gemini key in `~/.config/gemini/api_key`).
