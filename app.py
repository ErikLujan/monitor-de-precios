import subprocess
import sys
from pathlib import Path

def main() -> None:
    app_path = Path("src/monitor_de_precios/ui/streamlit_app.py")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(app_path),
            "--server.headless",
            "true",
            "--server.port",
            "7860",
        ],
        check=True,
    )

if __name__ == "__main__":
    main()