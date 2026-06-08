import os
from pathlib import Path

from dotenv import load_dotenv

from arithlog import create_app

dotenv_path = Path(__file__).resolve().parent / '.env'
if dotenv_path.exists():
    load_dotenv(dotenv_path)


config_name = os.getenv('FLASK_CONFIG', 'production')
app = create_app(config_name)
