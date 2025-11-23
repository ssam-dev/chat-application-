"""
Utility functions for Chat Application
Common utilities used across server and client.
"""

import os
import re
import hashlib
import json
from datetime import datetime
from pathlib import Path

# ============================================================================
# String Validation
# ============================================================================

def validate_username(username):
    """Validate username format and length."""
    if not username:
        return False, "Username cannot be empty"
    
    if len(username) < 3:
        return False, "Username must be at least 3 characters"
    
    if len(username) > 20:
        return False, "Username must not exceed 20 characters"
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username can only contain letters, numbers, and underscores"
    
    return True, "Valid username"

def validate_password(password):
    """Validate password strength."""
    if not password:
        return False, "Password cannot be empty"
    
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    
    if len(password) > 100:
        return False, "Password must not exceed 100 characters"
    
    return True, "Valid password"

def validate_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(pattern, email):
        return False, "Invalid email format"
    
    return True, "Valid email"

def validate_room_name(room_name):
    """Validate chat room name."""
    if not room_name:
        return False, "Room name cannot be empty"
    
    if len(room_name) < 2:
        return False, "Room name must be at least 2 characters"
    
    if len(room_name) > 50:
        return False, "Room name must not exceed 50 characters"
    
    return True, "Valid room name"

# ============================================================================
# Hashing and Encoding
# ============================================================================

def hash_password(password):
    """Hash password using SHA-256."""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(password, hashed):
    """Verify password against hash."""
    return hash_password(password) == hashed

def create_file_hash(file_path):
    """Create SHA-256 hash of file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

# ============================================================================
# File Handling
# ============================================================================

def is_valid_file_extension(filename, allowed_extensions):
    """Check if file has allowed extension."""
    if '*' in allowed_extensions:
        return True  # All extensions allowed
    
    file_ext = Path(filename).suffix.lower().lstrip('.')
    return file_ext in [ext.lower() for ext in allowed_extensions]

def get_safe_filename(filename):
    """Remove unsafe characters from filename."""
    # Remove path separators and unsafe characters
    unsafe_chars = r'[<>:"/\\|?*]'
    safe_name = re.sub(unsafe_chars, '', filename)
    return safe_name[:255]  # Max 255 chars

def format_file_size(bytes_size):
    """Format file size to human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"

def ensure_directory_exists(directory_path):
    """Create directory if it doesn't exist."""
    Path(directory_path).mkdir(parents=True, exist_ok=True)

# ============================================================================
# Date and Time
# ============================================================================

def get_timestamp():
    """Get current timestamp in ISO format."""
    return datetime.now().isoformat()

def format_datetime(dt_string):
    """Format ISO datetime to readable format."""
    try:
        dt = datetime.fromisoformat(dt_string)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return dt_string

def get_time_ago(dt_string):
    """Get human-readable time difference."""
    try:
        dt = datetime.fromisoformat(dt_string)
        now = datetime.now()
        diff = now - dt
        
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return "just now"
        elif seconds < 3600:
            minutes = int(seconds / 60)
            return f"{minutes}m ago"
        elif seconds < 86400:
            hours = int(seconds / 3600)
            return f"{hours}h ago"
        else:
            days = int(seconds / 86400)
            return f"{days}d ago"
    except:
        return "unknown"

# ============================================================================
# JSON Utilities
# ============================================================================

def create_json_message(action, **kwargs):
    """Create a JSON message."""
    message = {'action': action}
    message.update(kwargs)
    return json.dumps(message)

def parse_json_message(json_string):
    """Parse JSON message safely."""
    try:
        return json.loads(json_string)
    except json.JSONDecodeError:
        return None

def validate_message(message_dict, required_fields):
    """Validate message has required fields."""
    for field in required_fields:
        if field not in message_dict:
            return False, f"Missing required field: {field}"
    return True, "Valid message"

# ============================================================================
# Text Processing
# ============================================================================

def sanitize_text(text, max_length=5000):
    """Sanitize and limit text."""
    if not isinstance(text, str):
        return ""
    
    # Remove null characters
    text = text.replace('\x00', '')
    
    # Limit length
    if len(text) > max_length:
        text = text[:max_length]
    
    return text.strip()

def truncate_text(text, max_length=50):
    """Truncate text with ellipsis."""
    if len(text) > max_length:
        return text[:max_length-3] + "..."
    return text

def highlight_mentions(text):
    """Find @mentions in text."""
    pattern = r'@([a-zA-Z0-9_]+)'
    mentions = re.findall(pattern, text)
    return mentions

def highlight_urls(text):
    """Find URLs in text."""
    pattern = r'https?://[^\s]+'
    urls = re.findall(pattern, text)
    return urls

# ============================================================================
# Formatting
# ============================================================================

def format_message_display(sender, content, timestamp):
    """Format message for display."""
    try:
        dt = datetime.fromisoformat(timestamp)
        time_str = dt.strftime("%H:%M")
    except:
        time_str = "00:00"
    
    return f"[{time_str}] {sender}: {content}"

def format_system_message(message):
    """Format system message."""
    return f"[SYSTEM] {message}"

def format_user_status(username, online):
    """Format user status."""
    status = "🟢 Online" if online else "🔴 Offline"
    return f"{username} {status}"

# ============================================================================
# Logging Utilities
# ============================================================================

class SimpleLogger:
    """Simple logging utility."""
    
    def __init__(self, name, level='INFO'):
        self.name = name
        self.level = level
    
    def debug(self, message):
        if self.level in ['DEBUG']:
            print(f"[DEBUG] {self.name}: {message}")
    
    def info(self, message):
        if self.level in ['DEBUG', 'INFO']:
            print(f"[INFO] {self.name}: {message}")
    
    def warning(self, message):
        if self.level in ['DEBUG', 'INFO', 'WARNING']:
            print(f"[WARNING] {self.name}: {message}")
    
    def error(self, message):
        print(f"[ERROR] {self.name}: {message}")

# ============================================================================
# Statistics
# ============================================================================

def calculate_statistics(data_list):
    """Calculate basic statistics."""
    if not data_list:
        return None
    
    return {
        'total': len(data_list),
        'average': sum(data_list) / len(data_list),
        'minimum': min(data_list),
        'maximum': max(data_list)
    }

def get_storage_info(directory):
    """Get storage information for directory."""
    total_size = 0
    file_count = 0
    
    for dirpath, dirnames, filenames in os.walk(directory):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            if os.path.exists(filepath):
                total_size += os.path.getsize(filepath)
                file_count += 1
    
    return {
        'total_size': total_size,
        'formatted_size': format_file_size(total_size),
        'file_count': file_count
    }

# ============================================================================
# Testing Utilities
# ============================================================================

def test_network_connectivity(host, port, timeout=5):
    """Test network connectivity to server."""
    import socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        sock.close()
        return True
    except:
        return False

def test_database_connection(db_path):
    """Test database connection."""
    try:
        import sqlite3
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        conn.close()
        return True
    except:
        return False

# ============================================================================
# Example Usage
# ============================================================================

"""
# Validation
is_valid, msg = validate_username("alice123")
print(msg)

# Password handling
hashed = hash_password("mypassword")
verified = verify_password("mypassword", hashed)

# File operations
safe_name = get_safe_filename("my<bad>file.txt")
size_str = format_file_size(1024*1024*50)  # "50.00 MB"

# DateTime
timestamp = get_timestamp()
formatted = format_datetime(timestamp)

# Logging
logger = SimpleLogger("ChatApp", level='INFO')
logger.info("Application started")

# JSON messages
msg = create_json_message('send_message', room_id=1, content='Hello')
parsed = parse_json_message(msg)
"""
