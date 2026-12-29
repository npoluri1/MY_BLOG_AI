"""Live AI agents for MY_BLOG_AI. The project itself is untouched; this app runs beside it."""

import sys
from pathlib import Path

# the shared studio sits in _agent_studio, somewhere above this project
STUDIO = next((p / "_agent_studio" for p in Path(__file__).resolve().parents if (p / "_agent_studio" / "shared").is_dir()), None)
if STUDIO is None:
    raise SystemExit("The folder _agent_studio was not found above this project.")
if str(STUDIO) not in sys.path:
    sys.path.insert(0, str(STUDIO))

from shared.agent_studio.__main__ import build

PROJECT = Path(__file__).resolve().parent.parent
app = build("MY_BLOG_AI", str(PROJECT))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
