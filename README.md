# MarketPilot 🚀

### Open-source AI toolkit for digital marketers.

MarketPilot is a practical, privacy-conscious toolkit for SEO, content marketing,
social media and campaign utilities. It is designed to be useful without requiring
an AI API key for its core features.

## Features

- 🔍 SEO keyword clustering
- 📝 Meta title & description helpers
- 📊 Basic content scoring
- 📱 Social media caption generation
- 🔗 UTM campaign builder
- 🧠 AI-ready prompt library
- 🌐 Simple browser UI
- 🧪 Automated tests

## Quick start

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:8000`.

## Project structure

```text
marketpilot/
├── app.py
├── requirements.txt
├── marketpilot/
│   ├── seo/
│   ├── social/
│   ├── campaigns/
│   └── ai/
├── templates/
├── static/
└── tests/
```

## Roadmap

- [x] UTM builder
- [x] Basic content scoring
- [x] Keyword clustering
- [x] Social caption helper
- [ ] Optional LLM provider adapters
- [ ] Google Search Console integration
- [ ] Export/reporting dashboard
- [ ] Community plugin system

## Contributing

See `CONTRIBUTING.md`. Issues and pull requests are welcome.

## License

MIT. See `LICENSE`.

## Maintainer

Mubashir Shafi Khan — Digital Marketer interested in AI, automation and open source.
