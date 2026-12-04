import os
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from schemas import FridgeBase



load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
app = FastAPI(title="Backend")

