# Digital Access Hub – Prototype Feature

This is a minimal, accessible prototype for the Capstone Milestone (Week 8). It provides a searchable list of digital-inclusion programs filtered by ZIP code and category.

## Run Locally

```bash
# 1) Create a virtual environment (optional but recommended)
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
python app.py

# The app will run at:
# http://127.0.0.1:5000
```

## Demo Outline (≤ 5 minutes)

1. **Repo tour (20–40 sec)**: Show folders: `templates/`, `static/`, `data/`, `app.py`, `requirements.txt`.
2. **Accessibility choices (30–45 sec)**: High contrast, focus outlines, labeled inputs, ARIA live region.
3. **Run the app (1–2 min)**: Start Flask, load the page, search by ZIP `11201`, filter by category.
4. **Error handling (20–30 sec)**: Show “No programs found” state.
5. **Wrap-up (20–30 sec)**: Mention inclusive design, mobile-friendly layout, and next steps.

## Notes on Inclusion
- Keyboard-only navigation supported.
- Screen-reader announcements via `role="status"` and `aria-live="polite"`.
- Color choices and font sizes target WCAG 2.2 AA readability.
