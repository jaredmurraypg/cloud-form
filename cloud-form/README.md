
# Cloud Form (Replit)
A tiny Flask app that renders a webform and stores submissions in SQLite (messages.db). Works on Replit free tier.

## Run
1. Click **Run** in Replit.
2. Open the public URL shown on the right.
3. Submit the form, then visit `/items` to see saved rows.

## Files
- `app.py` — Flask app with routes `/` (form), `/submit` (POST), `/items` (JSON dump)
- `requirements.txt` — pins Flask version
