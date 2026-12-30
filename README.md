# Рядом

A phone page that interprets a German conversation for a Russian (or Ukrainian) speaker and keeps a note per matter ("case"). One file, `index.html`, no build, no server.

- Microphone audio is cut into phrases at pauses. Each phrase goes to an audio-capable model through OpenRouter or Google, which returns transcript and translation. The last notes of the same case go along as background.
- Cases, text and the API key stay in the phone's browser storage. The app saves no audio. Requests through OpenRouter ask for zero data retention and no data collection; with a Google key, Google's own API terms apply.
- Letters follow the text size set in the iPhone settings. On a small screen or with large letters the talk starts in a clean view: only the translations, the newest as large as fits. Settings can change it.
- «Читать мне» reads the other person's words aloud in the owner's language. The choice is saved. The microphone ignores speech while the phone talks.
- «На столе» splits the screen: German in the upper half, the owner's language in the lower one. The upper half is upside down for someone sitting opposite. Two people sitting side by side use the normal chat, which shows both languages.
- Setup on iPhone: open the page over HTTPS and follow the screens: add to the Home Screen, choose Google (paste a Google AI Studio key, checked on the spot) or OpenRouter ($10 limit prefilled).
- Local test: `python3 dev/serve.py`, then `http://localhost:8787/?dev` (uses the Gemini key in `~/.config/gemini/api_key`).
