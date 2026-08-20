import json
import os
import urllib.error
import urllib.request

SUPABASE_URL = "https://bkytwvvhbqogepcyztbq.supabase.co"
SUPABASE_ANON_KEY = "sb_publishable_vSlv2LJ5U1ZDRpQmchoZ3w_HUBb1w-V"
SCORES_ENDPOINT = f"{SUPABASE_URL}/rest/v1/scores"
REQUEST_TIMEOUT = 6


def _headers(prefer=None):
    headers = {
        "apikey": SUPABASE_ANON_KEY,
        "Authorization": f"Bearer {SUPABASE_ANON_KEY}",
        "Content-Type": "application/json",
    }
    if prefer:
        headers["Prefer"] = prefer
    return headers


def submit_score(name, score, theme_key, level):
    """Submits a score to the global Supabase leaderboard. Returns True on success, False if offline/rejected."""
    payload = json.dumps(
        {
            "player_name": (name or "Jugador").strip()[:20] or "Jugador",
            "score": int(score),
            "theme": theme_key,
            "level": int(level),
        }
    ).encode("utf-8")

    request = urllib.request.Request(
        SCORES_ENDPOINT, data=payload, headers=_headers(prefer="return=minimal"), method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            return 200 <= response.status < 300
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError):
        return False


def fetch_top_scores(limit=10):
    """Fetches the global top scores from Supabase. Returns a list (possibly empty), or None if offline/failed."""
    url = f"{SCORES_ENDPOINT}?select=player_name,score,theme,level,created_at&order=score.desc&limit={int(limit)}"
    request = urllib.request.Request(url, headers=_headers())
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            data = json.loads(response.read().decode("utf-8"))
        return [
            {
                "name": row["player_name"],
                "score": row["score"],
                "theme": row["theme"],
                "level": row["level"],
            }
            for row in data
        ]
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, KeyError):
        return None


# --- Local, per-machine convenience: remembers the last username typed. ---
# Not part of the leaderboard itself (which now lives in Supabase).

def _data_dir():
    base = os.environ.get("APPDATA") or os.path.expanduser("~")
    path = os.path.join(base, "PacMan")
    os.makedirs(path, exist_ok=True)
    return path


def _settings_path():
    return os.path.join(_data_dir(), "settings.json")


def load_last_username():
    path = _settings_path()
    if not os.path.isfile(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("last_username", "")
    except (json.JSONDecodeError, OSError):
        return ""


def save_last_username(name):
    try:
        with open(_settings_path(), "w", encoding="utf-8") as f:
            json.dump({"last_username": name}, f)
    except OSError:
        pass
