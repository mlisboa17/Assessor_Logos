/# System Requirements

## Supported platforms
- Windows 10+ and Unix-like systems (Linux, macOS).

## Python
- **Supported Python versions:** 3.10+ (project uses pyproject.target-version py310; tested locally on CPython 3.14 but ensure at least 3.10).

## Runtime dependencies
- Required:
  - `requests` — only needed for Telegram send operations.
  - `google-genai` (or legacy `google-generativeai`) — used for AI text/image processing in the bot.
- Optional (used for HTML dashboards):
  - `matplotlib` — used by `generate_html_dashboard` for static HTML reports.
  - `plotly` — required for interactive dashboards with `--interactive`.

Install runtime deps with:

```bash
pip install -r requirements.txt  # if available
# or
pip install requests google-genai matplotlib plotly
# for legacy compatibility:
# pip install google-generativeai
```

## Development dependencies
- Tools used in development and tests:
  - `pytest` (test runner)
  - `black` (code formatting)
  - `flake8` (linting)

Install dev dependencies with:

```bash
pip install -r requirements-dev.txt
```

## Environment variables
- `TELEGRAM_BOT_TOKEN` — optional, used by `finance send` to send reports to Telegram.
- `TELEGRAM_CHAT_ID` — optional, used with `TELEGRAM_BOT_TOKEN`.

If not provided via env vars, they can be supplied with `--token` and `--chat` CLI flags.

## File locations / data
- Default DB file: `data/finance.json` (can be overridden with `--db PATH`).
- Reports generated to filesystem when `--format html` or `--format csv`/`json` with `--out` option.

## Testing
- Run unit tests with:

```bash
python -m pytest -q
```

All tests currently pass locally (32 passed at time of writing).

## Notes & compatibility
- CLI date inputs accept ISO datetimes or `YYYY-MM-DD` dates. Dates are normalized to UTC internally to avoid timezone comparison issues.
- Interactive Plotly dashboards require `plotly` and will print a helpful message if `plotly` is not installed.
- Telegram operations use `requests` and will raise errors if network or credentials are invalid; tests mock out network behaviour.

---

If you want, I can:
- add this file to `CHANGELOG.md` entry, or
- create a minimal `requirements.txt` for runtime dependencies.

Tell me which you'd prefer.