import os
import sys
import traceback
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

# Add repository root to path so we can import src modules
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

try:
    from src import f1_data
except Exception as e:
    f1_data = None

app = FastAPI(title="F1 Race Replay — Web Prototype")

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "frontend")
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/api/ping")
async def ping():
    return {"status": "ok"}


@app.get("/api/replay")
async def get_replay(year: Optional[int] = None, round: Optional[int] = None, session: str = "R", limit: int = 200):
    """Return a replay payload.

    If `year` or `round` is not provided, a small mocked demo payload is returned so the frontend can work without fetching big datasets.
    """

    # Mock demo data when params not provided (fast to return and useful for prototype)
    if year is None or round is None:
        demo = {
            "frames": [
                {"t": 0.0, "drivers": {"HAM": {"position": 1, "speed": 320.0}, "VER": {"position": 2, "speed": 319.5}}},
                {"t": 0.04, "drivers": {"HAM": {"position": 1, "speed": 318.0}, "VER": {"position": 2, "speed": 317.8}}},
                {"t": 0.08, "drivers": {"HAM": {"position": 1, "speed": 316.2}, "VER": {"position": 2, "speed": 315.9}}},
            ],
            "driver_colors": {"HAM": [255, 0, 0], "VER": [0, 128, 255]},
            "total_laps": 56,
        }
        return JSONResponse(demo)

    # If f1_data is not importable, return an explanatory error
    if f1_data is None:
        raise HTTPException(status_code=500, detail="`src.f1_data` could not be imported on the server. Check server logs.")

    try:
        # Enable cache and load the session (this may take some time)
        f1_data.enable_cache()
        session_obj = f1_data.load_session(year, round, session_type=session)

        payload = f1_data.get_race_telemetry(session_obj, session_type=session)

        # Limit frames for quick responses (frontend can request different sizes later)
        frames = payload.get("frames", [])[:limit]
        driver_colors = payload.get("driver_colors", {})
        total_laps = payload.get("total_laps", None)

        return JSONResponse({"frames": frames, "driver_colors": driver_colors, "total_laps": total_laps})

    except Exception as e:
        tb = traceback.format_exc()
        raise HTTPException(status_code=500, detail={"error": str(e), "traceback": tb})


@app.get("/")
async def serve_index():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    return FileResponse(index_path)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
