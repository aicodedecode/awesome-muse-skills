---
name: chess-analyzer
description: Install and use Chess Analyzer, an app that photographs handwritten chess scoresheets, recognizes the moves with a vision model, and produces a Stockfish game review with kid-friendly coaching. Use when a user wants to scan or transcribe a paper scoresheet from a scholastic or club tournament, review a young player's game, set up scoresheet OCR, or asks how to install or run the chess-analyzer app (as a Muse space, with Docker, or with Bun).
license: MIT
category: sports
---

# Chess Analyzer

Chess Analyzer turns a photo of a handwritten scoresheet into a reviewed,
engine-analyzed game: upload up to 6 pages, recognition runs in the
background, uncertain moves are flagged yellow for a human check against the
photo, and after confirmation Stockfish produces an evaluation curve, move
classifications (Best / Excellent / Good / Inaccuracy / Mistake / Miss /
Blunder), turning points, accuracy by game phase, coaching notes that name
the opponent's threat and the tactical motif, and a "find a better move"
retry quiz. Reviews are bilingual (English and Chinese).

Source: https://github.com/mslitao/chess-analyzer (MIT). The same codebase
runs in two deployments; pick based on what the user has.

## Install path A: Muse space (user has Muse)

This is the zero-key path: recognition, storage, and background tasks come
from the Muse runtime.

1. Clone the repository.
2. Deploy it as a TypeScript space. The runtime provides
   `@hatch/space-sdk` (it is intentionally not an npm dependency of the
   repo), applies the Drizzle migrations in `drizzle/`, and serves the
   client with the action endpoint.
3. Set the tracked player: `PLAYER_NAME` environment variable if the
   deployment supports it, otherwise change the fallback default in
   `server/src/actions.ts` (`const PLAYER_NAME = "Alex"`) to the
   player's name as written on scoresheets. `OWNER_NAME` works the same way
   for who confirms scoresheets.
4. Verify: open the space, import a game or photograph a scoresheet, and
   confirm the game appears in review and analysis can start.
5. Tell the user the daily workflow below.

Do not ask the user for an API key on this path; none is needed.

## Install path B: standalone, anyone (Docker)

For users without Muse. Requires Docker and the user's own vision-model API
key (OpenAI, Anthropic, or Gemini).

```bash
git clone https://github.com/mslitao/chess-analyzer.git
cd chess-analyzer
cp .env.example .env
# Edit .env: PLAYER_NAME=<player>, AI_PROVIDER=openai|anthropic|gemini,
# AI_API_KEY=<their key>. Optionally AI_MODEL=<vision model>.
docker compose up -d --build
```

Then open http://localhost:3000. Data (SQLite + photos) persists in the
`chess-analyzer-data` volume. The app has no login and Compose binds it to
127.0.0.1 only; do not expose it publicly without the user's own
authenticated reverse proxy.

No key yet: `AI_PROVIDER=stub docker compose up -d --build` smoke-tests the
install with canned recognition. Warn the user that stub OCR/coaching is
fake and must not be used for real games.

## Install path C: standalone, no Docker (Bun)

```bash
git clone https://github.com/mslitao/chess-analyzer.git
cd chess-analyzer
cp .env.example .env   # PLAYER_NAME + AI_PROVIDER + AI_API_KEY
bun install
bun run start
```

Open http://localhost:3000. First run creates `./data` (database + photos)
and applies migrations automatically.

## Configuration reference

All configuration is environment variables; see `.env.example` for the
annotated list. The ones that matter:

- `PLAYER_NAME` — tracked player; coaching/accuracy/profile focus on them.
- `AI_PROVIDER` — `openai`, `anthropic`, `gemini`, or `stub`. Empty
  auto-detects from `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GEMINI_API_KEY`.
- `AI_API_KEY` — the user's key for that provider.
- `AI_MODEL` — vision model; defaults are `gpt-4o-mini` (OpenAI),
  `claude-sonnet-4-5` (Anthropic), `gemini-2.0-flash` (Gemini). Recognition
  quality is mostly model quality; suggest a stronger model for difficult
  handwriting.
- `AI_BASE_URL` — optional OpenAI-compatible endpoint or proxy.
- `PORT`, `HOST`, `DATA_DIR` — listen and storage settings.

Privacy: in the standalone deployment, scoresheet photos are sent only to
the AI provider the user configured. Everything else stays local. Say this
plainly when helping a user choose a provider; never ask them to paste an
API key into chat — they put it in their own `.env`.

## Daily workflow (teach the user this)

1. **Import**: photograph the scoresheet pages in order (up to 6), straight-on
   with the whole sheet in frame, or pick photos from the library. Upload
   takes seconds; recognition runs in the background (usually 1–3 minutes)
   and the game opens in review automatically. Leaving the page is fine.
2. **Review**: confirm player names, date, and result. Tap each yellow move
   and compare it with the photo row shown beside it; choose the correct
   legal candidate or type SAN. Yellow means "best-effort guess, please
   check", not an error. A chain-break flag means a move was probably
   missed or misrecorded at that point — fixing that ply re-derives the
   rest of the game automatically. Append missing tail moves manually if
   the sheet ran past the last page.
3. **Confirm, then analyze**: confirmation unlocks Stockfish analysis, which
   runs in the background (up to two games at once) and resumes by itself
   after interruptions.
4. **Study**: read the turning points and key mistakes first, then run the
   retry quiz — find a better move in each mistake position before
   revealing the engine's answer.
5. **Export**: PGN (paste into Lichess), a one-page HTML review to share, a
   tournament recap for multi-round days, or a full archive ZIP backup from
   the profile tab.

## Troubleshooting

- "No AI provider is configured" (standalone): `AI_PROVIDER`/`AI_API_KEY`
  missing in `.env`; set them and restart. The server log prints the chosen
  provider/model at startup and the provider's own error on failure.
- Poor recognition: stronger `AI_MODEL`, better photo (flat, full sheet,
  good light), pages in order. Inconsistent scoresheets (missed or extra
  recorded moves) never fail recognition by design — they surface as yellow
  guesses and chain breaks for the review step.
- HEIC photos convert in the browser; if that fails, suggest iPhone
  "Most Compatible" camera format or exporting JPEG.
- Port conflict: change `PORT` in `.env` (and the Compose published port).
- Verify an install without a key: `AI_PROVIDER=stub`, then upload any
  photo — a canned game should appear in review — and run analysis to
  completion. That proves upload, background jobs, Stockfish, and storage;
  only real OCR quality remains unverified until a real key is used.
