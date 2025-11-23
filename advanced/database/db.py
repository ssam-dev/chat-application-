"""
Advanced Chat Application - Database Module
Handles user authentication, message history, and storage.
"""

import sqlite3
import hashlib
import json
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, db_path='chat_app.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                avatar_path TEXT,
                online_status INTEGER DEFAULT 0
            )
        ''')
        
        # Chat rooms table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_rooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_name TEXT UNIQUE NOT NULL,
                created_by TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                description TEXT,
                FOREIGN KEY(created_by) REFERENCES users(username)
            )
        ''')
        
        # Messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id INTEGER NOT NULL,
                sender TEXT NOT NULL,
                content TEXT NOT NULL,
                message_type TEXT DEFAULT 'text',
                media_path TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(room_id) REFERENCES chat_rooms(id),
                FOREIGN KEY(sender) REFERENCES users(username)
            )
        ''')
        
        # Room members table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS room_members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id INTEGER NOT NULL,
                username TEXT NOT NULL,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(room_id) REFERENCES chat_rooms(id),
                FOREIGN KEY(username) REFERENCES users(username),
                UNIQUE(room_id, username)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def hash_password(password):
        """Hash password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, password, email):
        """Register a new user."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            hashed_password = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users (username, password, email)
                VALUES (?, ?, ?)
            ''', (username, hashed_password, email))
            
            conn.commit()
            conn.close()
            return True, "User registered successfully!"
        except sqlite3.IntegrityError as e:
            return False, "Username or email already exists!"
        except Exception as e:
            return False, f"Registration error: {str(e)}"
    
    def authenticate_user(self, username, password):
        """Authenticate user credentials."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            hashed_password = self.hash_password(password)
            cursor.execute('''
                SELECT username FROM users WHERE username = ? AND password = ?
            ''', (username, hashed_password))
            
            result = cursor.fetchone()
            conn.close()
            
            return result is not None
        except Exception as e:
            return False
    
    def set_user_online(self, username, online=True):
        """Update user online status."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE users SET online_status = ? WHERE username = ?
            ''', (1 if online else 0, username))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return False
    
    def get_user_info(self, username):
        """Get user information."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT username, email, avatar_path, online_status, created_at
                FROM users WHERE username = ?
            ''', (username,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    'username': result[0],
                    'email': result[1],
                    'avatar': result[2],
                    'online': result[3],
                    'created': result[4]
                }
            return None
        except Exception as e:
            return None
    
    def create_room(self, room_name, creator, description=""):
        """Create a new chat room."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO chat_rooms (room_name, created_by, description)
                VALUES (?, ?, ?)
            ''', (room_name, creator, description))
            
            room_id = cursor.lastrowid
            
            # Add creator to room members
            cursor.execute('''
                INSERT INTO room_members (room_id, username)
                VALUES (?, ?)
            ''', (room_id, creator))
            
            conn.commit()
            conn.close()
            return True, room_id
        except sqlite3.IntegrityError:
            return False, "Room already exists!"
        except Exception as e:
            return False, str(e)
    
    def get_all_rooms(self):
        """Get all available chat rooms."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, room_name, created_by, description, created_at
                FROM chat_rooms ORDER BY created_at DESC
            ''')
            
            rooms = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': r[0],
                    'name': r[1],
                    'creator': r[2],
                    'description': r[3],
                    'created': r[4]
                }
                for r in rooms
            ]
        except Exception as e:
            return []
    
    def join_room(self, room_id, username):
        """Add user to a chat room."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO room_members (room_id, username)
                VALUES (?, ?)
            ''', (room_id, username))
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False  # User already in room
        except Exception as e:
            return False
    
    def leave_room(self, room_id, username):
        """Remove user from a chat room."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                DELETE FROM room_members WHERE room_id = ? AND username = ?
            ''', (room_id, username))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return False
    
    def save_message(self, room_id, sender, content, message_type='text', media_path=None):
        """Save a message to the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO messages (room_id, sender, content, message_type, media_path)
                VALUES (?, ?, ?, ?, ?)
            ''', (room_id, sender, content, message_type, media_path))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return False
    
    def get_room_messages(self, room_id, limit=100):
        """Get message history for a room."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, sender, content, message_type, media_path, timestamp
                FROM messages WHERE room_id = ?
                ORDER BY timestamp ASC LIMIT ?
            ''', (room_id, limit))
            
            messages = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': m[0],
                    'sender': m[1],
                    'content': m[2],
                    'type': m[3],
                    'media': m[4],
                    'timestamp': m[5]
                }
                for m in messages
            ]
        except Exception as e:
            return []
    
    def get_room_members(self, room_id):
        """Get members of a chat room."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT username FROM room_members WHERE room_id = ?
            ''', (room_id,))
            
            members = [m[0] for m in cursor.fetchall()]
            conn.close()
            
            return members
        except Exception as e:
            return []
