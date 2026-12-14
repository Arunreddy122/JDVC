"""
Database Manager for JDVC Memory

This module handles long-term memory using SQLite.
It stores previous commands, responses, timestamps, and user preferences.
"""

import sqlite3
import datetime
import os

# Define the absolute path to the database file (in the same directory as this script)
DB_PATH = os.path.join(os.path.dirname(__file__), 'memory.db')

def init_db():
    """Initializes the database and creates the necessary tables if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1. Table for Conversation History (Commands & Responses)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_command TEXT NOT NULL,
            assistant_response TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    
    # 2. Table for User Preferences (Key-Value pairs)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def log_conversation(user_command: str, assistant_response: str):
    """
    Saves a command and its response to the database with a timestamp.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute(
        "INSERT INTO conversations (user_command, assistant_response, timestamp) VALUES (?, ?, ?)",
        (user_command, assistant_response, timestamp)
    )
    
    conn.commit()
    conn.close()

def get_recent_conversations(limit: int = 5) -> list:
    """
    Retrieves the most recent conversations from the database.
    Returns a list of tuples: (user_command, assistant_response, timestamp)
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Order by ID descending to get the newest first
    cursor.execute(
        "SELECT user_command, assistant_response, timestamp FROM conversations ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    
    results = cursor.fetchall()
    conn.close()
    
    return results

def set_preference(key: str, value: str):
    """
    Saves or updates a user preference (e.g., 'user_name': 'Arun').
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Use REPLACE to insert or update if the key already exists (requires PRIMARY KEY on key)
    cursor.execute(
        "REPLACE INTO preferences (key, value) VALUES (?, ?)",
        (key, value)
    )
    
    conn.commit()
    conn.close()

def get_preference(key: str) -> str:
    """
    Retrieves a user preference by key. Returns None if not found.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT value FROM preferences WHERE key = ?", (key,))
    result = cursor.fetchone()
    
    conn.close()
    
    if result:
        return result[0]
    return None

# Initialize the database automatically when this module is imported
init_db()
