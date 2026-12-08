[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# Video Content Factory

Video Content Factory is a web application for organizing early-stage content ideas, AI-generated scripts, and browser-native dialogue Text-to-Speech (TTS) synthesis. It ships with a browser-native standalone runtime (`browser-edition/`) using in-browser SQLite WASM + OPFS persistence, alongside a FastAPI + SQLite reference backend (`backend/`, `frontend/`).

## Quickstart

### Browser Edition (Primary Runtime)

```sh
python3 browser-edition/serve.py --port 8012
```

Open [http://127.0.0.1:8012](http://127.0.0.1:8012) in a modern Chromium browser.

### FastAPI Fallback Runtime

```sh
./install.sh
./run.sh
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

### Docker

```sh
docker compose -f docker/compose.yaml up --build
```

## Configuration & Tests

- Default runtime settings live in [`config/default.json`](config/default.json).
- Run the backend unit test suite:

```sh
python3 -m unittest discover -s tests -v
```

- See [the verification report](docs/verification-report.md) for detailed Sprint 01/02 verification results.

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/vid-factory)](https://getaiatlas.com/projects/jpeckenpaugh/vid-factory)
