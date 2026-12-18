import os
import shutil
from datetime import datetime
from config import DATABASE_URL, SNAPSHOT_DIR

def _resolve_sqlite_path() -> str | None:
    if not DATABASE_URL.startswith("sqlite"):
        return None
    raw = DATABASE_URL.split("///")[-1]
    return os.path.abspath(raw)

def create_snapshot() -> str:
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)
    src = _resolve_sqlite_path()
    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    dst = os.path.join(SNAPSHOT_DIR, f"snapshot_{ts}.db")
    if src and os.path.exists(src):
        shutil.copy2(src, dst)
    else:
        with open(dst, "wb") as f:
            f.write(b"")
    return dst

def list_snapshots() -> list[str]:
    if not os.path.exists(SNAPSHOT_DIR):
        return []
    files = sorted(
        [f for f in os.listdir(SNAPSHOT_DIR) if f.endswith(".db")],
        reverse=True,
    )
    return [os.path.join(SNAPSHOT_DIR, f) for f in files]

def rollback_latest_snapshot() -> str | None:
    snaps = list_snapshots()
    src = _resolve_sqlite_path()
    if not snaps or not src:
        return None
    latest = snaps[0]
    shutil.copy2(latest, src)
    return latest
