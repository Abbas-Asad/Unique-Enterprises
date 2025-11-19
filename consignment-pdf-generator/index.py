import subprocess
import os
from pathlib import Path

def handler(request):
    port = os.environ.get("PORT", "8501")

    # Ensure absolute path
    main_path = Path(__file__).parent / "main.py"

    subprocess.Popen(
        [
            "streamlit",
            "run",
            str(main_path),
            "--server.port",
            port,
            "--server.address",
            "0.0.0.0"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    return f"Streamlit app running on port {port}"
