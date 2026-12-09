# Entry point for Streamlit Cloud deployments whose main file is set to streamlit_app.py.
# All of the app lives in app.py; this file simply runs it.
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().with_name("app.py")), run_name="__main__")
