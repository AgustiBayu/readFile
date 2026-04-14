import os
import yaml
from dotenv import load_dotenv

load_dotenv()

def get_db_config():    
    """Membaca file .env"""
    return {
        "user": os.getenv("DB_USER"),
        "pass": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "name": os.getenv("DB_NAME")
    }

def load_config():
    """Membaca file config.yaml"""
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)