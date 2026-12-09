<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# vid-factory

A local-first studio for organizing video content ideas, drafting AI-assisted
scripts, and synthesizing dialogue in the browser — with a FastAPI + SQLite
reference backend.

[![CI](https://github.com/jpeckenpaugh/vid-factory/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/vid-factory/actions/workflows/ci.yml)
[![Deploy](https://github.com/jpeckenpaugh/vid-factory/actions/workflows/deploy.yml/badge.svg)](https://vid.livive.net/)

**▶ [Open the browser workspace](https://vid.livive.net/)** — manage projects,
generate scripts with your own AI provider, and synthesize dialogue TTS; all
data stays in the browser.

<p align="center">
  <a href="https://vid.livive.net/">
    <img src="demos/latest/gallery/05-wasm-tts-studio.png" alt="vid-factory browser workspace showing a project draft, AI script generator, and saved TTS audio" width="100%">
  </a>
</p>
<p align="center"><sub>Browser workspace: project drafts, AI script generation, and persisted TTS audio · <a href="https://vid.livive.net/">Play live</a> · <a href="demos/latest/demo.webm">30-second demo</a> · <a href="https://www.livive.net/p/vid-factory/">Livive project page</a></sub></p>

## What it is

- **Browser-native workspace.** Projects, applications, companies, and one
  script-or-prompt draft per project, all in a Bootstrap SPA.
- **SQLite in the browser.** `sql.js` runs the schema in a Web Worker; the
  workspace persists to OPFS and survives refreshes.
- **Portable by design.** Export the workspace as SQLite, validate and import a
  backup, or restore the seeded sample data.
- **Client-side AI scripts.** Call Gemini, OpenAI, or Ollama directly from the
  browser; keys stay in the local workspace and are stripped from exports.
- **Dialogue TTS.** Kokoro-js runs in WASM / WebGPU with multiple voices and
  speed control; synthesized audio is stored as SQLite blobs and replayable.
- **Reference runtime included.** A FastAPI + SQLite API and Bootstrap client
  live in `backend/` and `frontend/` for parity, Docker, and CI.

## Quick start

Primary browser runtime (no package install; Python 3 only for the static
server):

```sh
python3 browser-edition/serve.py --port 8012
```

Open <http://127.0.0.1:8012> in a current Chromium-based browser (OPFS requires
a secure local context).

FastAPI fallback runtime (Python 3.12):

```sh
./install.sh
./run.sh
```

Open <http://127.0.0.1:8000>.

Run the backend unit tests:

```sh
python3 -m unittest discover -s tests -v
```

Docker:

```sh
docker compose -f docker/compose.yaml up --build
```

## Documentation

| Doc | Contents |
| --- | --- |
| [Architecture](docs/architecture.md) | runtime boundary, SQLite schema, Worker RPC, AI/TTS data model |
| [Verification report](docs/verification-report.md) | baseline, Sprint 01/02 checks, sandbox limitations |
| [Concept](concept.md) | product scope and initial capabilities |
| [Environment notes](environment-notes.md) | Python 3.12 setup, runtime commands, caveats |

## Project layout

```
browser-edition/  primary static SPA, sql.js/OPFS worker, Kokoro TTS worker
backend/          FastAPI REST API, SQLite schema, repositories
frontend/         Bootstrap fallback UI served by FastAPI
tests/            backend persistence and schema unit tests
docs/             architecture and verification report
demos/            30-second demo, thumbnail, six gallery stills
config/           default ports, database path, TTS voice/speed bounds
docker/           container image and compose service
archive/          Sprint 01/02 briefs, scopes, and implementation history
test-runner/      Playwright showcase recording script
```

## License

No license has been declared for this repository yet. The vendored `sql.js`
runtime under `browser-edition/vendor/sql.js/` retains its own upstream license.

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/vid-factory)](https://getaiatlas.com/projects/jpeckenpaugh/vid-factory)
