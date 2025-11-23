"""
Configuration file for Chat Application
Centralized settings for both server and client.
"""

# ============================================================================
# SERVER CONFIGURATION
# ============================================================================

# Beginner Server
BEGINNER_SERVER = {
    'HOST': 'localhost',      # Server address ('0.0.0.0' for network)
    'PORT': 5000,             # Server port
    'MAX_CLIENTS': 50,        # Maximum concurrent connections
    'BUFFER_SIZE': 1024,      # Socket buffer size
    'TIMEOUT': 300,           # Connection timeout (seconds)
    'DEBUG': False            # Enable debug logging
}

# Advanced Server
ADVANCED_SERVER = {
    'HOST': 'localhost',      # Server address
    'PORT': 5001,             # Server port
    'MAX_CLIENTS': 10,        # Maximum concurrent connections
    'BUFFER_SIZE': 4096,      # Socket buffer size (larger for media)
    'TIMEOUT': 600,           # Connection timeout (seconds)
    'DATABASE': 'chat_app.db', # Database file path
    'MEDIA_DIR': 'media',     # Media storage directory
    'MESSAGE_HISTORY_LIMIT': 100,  # Messages to load per room
    'DEBUG': False            # Enable debug logging
}

# ============================================================================
# CLIENT CONFIGURATION
# ============================================================================

# Beginner Client
BEGINNER_CLIENT = {
    'SERVER_HOST': 'localhost',
    'SERVER_PORT': 5000,
    'BUFFER_SIZE': 1024,
    'RECONNECT_ATTEMPTS': 3,
    'RECONNECT_DELAY': 2      # seconds
}

# Advanced Client
ADVANCED_CLIENT = {
    'SERVER_HOST': 'localhost',
    'SERVER_PORT': 5001,
    'BUFFER_SIZE': 4096,
    'RECONNECT_ATTEMPTS': 3,
    'RECONNECT_DELAY': 2,
    'MEDIA_DIR': 'downloaded_media',
    'GUI_WIDTH': 1000,
    'GUI_HEIGHT': 700,
    'EMOJIS': ['😀', '😂', '😍', '❤️', '👍', '🔥', '😎', '🎉', '🚀', '✨', '💯', '👏']
}

# ============================================================================
# DATABASE CONFIGURATION
# ============================================================================

DATABASE_CONFIG = {
    'TYPE': 'sqlite3',
    'PATH': 'advanced/chat_app.db',
    'TIMEOUT': 5.0,
    'CHECK_SAME_THREAD': False,
    'ISOLATION_LEVEL': None,   # Autocommit mode
    
    # Schema
    'TABLES': {
        'users': {
            'columns': [
                'id INTEGER PRIMARY KEY AUTOINCREMENT',
                'username TEXT UNIQUE NOT NULL',
                'password TEXT NOT NULL',
                'email TEXT UNIQUE NOT NULL',
                'created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP',
                'avatar_path TEXT',
                'online_status INTEGER DEFAULT 0'
            ]
        },
        'chat_rooms': {
            'columns': [
                'id INTEGER PRIMARY KEY AUTOINCREMENT',
                'room_name TEXT UNIQUE NOT NULL',
                'created_by TEXT NOT NULL',
                'created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP',
                'description TEXT'
            ]
        },
        'messages': {
            'columns': [
                'id INTEGER PRIMARY KEY AUTOINCREMENT',
                'room_id INTEGER NOT NULL',
                'sender TEXT NOT NULL',
                'content TEXT NOT NULL',
                'message_type TEXT DEFAULT "text"',
                'media_path TEXT',
                'timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP'
            ]
        },
        'room_members': {
            'columns': [
                'id INTEGER PRIMARY KEY AUTOINCREMENT',
                'room_id INTEGER NOT NULL',
                'username TEXT NOT NULL',
                'joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP'
            ]
        }
    }
}

# ============================================================================
# SECURITY CONFIGURATION
# ============================================================================

SECURITY_CONFIG = {
    'PASSWORD_HASH': 'sha256',
    'PASSWORD_MIN_LENGTH': 6,
    'USERNAME_MIN_LENGTH': 3,
    'USERNAME_MAX_LENGTH': 20,
    'EMAIL_VALIDATION': True,
    'MAX_LOGIN_ATTEMPTS': 5,
    'LOGIN_ATTEMPT_TIMEOUT': 300,  # seconds
    'SESSION_TIMEOUT': 3600,         # seconds (1 hour)
    'SALT_LENGTH': 16
}

# ============================================================================
# MESSAGE CONFIGURATION
# ============================================================================

MESSAGE_CONFIG = {
    'MAX_MESSAGE_LENGTH': 5000,
    'MAX_FILE_SIZE': 50 * 1024 * 1024,  # 50 MB
    'ALLOWED_IMAGE_TYPES': ['png', 'jpg', 'jpeg', 'gif', 'bmp'],
    'ALLOWED_FILE_TYPES': ['*'],  # All files
    'MESSAGE_TYPES': ['text', 'emoji', 'media', 'notification'],
    'ENCODING': 'utf-8',
    'HISTORY_RETENTION_DAYS': 365
}

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

LOGGING_CONFIG = {
    'LEVEL': 'INFO',  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    'FORMAT': '[%(asctime)s] %(levelname)s - %(message)s',
    'DATE_FORMAT': '%H:%M:%S',
    'LOG_FILE': 'chat_app.log',
    'MAX_LOG_SIZE': 10 * 1024 * 1024,  # 10 MB
    'BACKUP_COUNT': 5,
    'CONSOLE_OUTPUT': True
}

# ============================================================================
# EMOJI CONFIGURATION
# ============================================================================

EMOJI_CONFIG = {
    'QUICK_EMOJIS': ['😀', '😂', '😍', '❤️', '👍', '🔥', '😎', '🎉', '🚀', '✨', '💯', '👏'],
    'EMOJI_PACK': {
        'SMILEYS': ['😀', '😃', '😄', '😁', '😆', '😅', '🤣', '😂'],
        'HEARTS': ['❤️', '🧡', '💛', '💚', '💙', '💜', '🖤'],
        'HANDS': ['👍', '👎', '👊', '✊', '👏', '🙌', '🤝'],
        'CELEBRATION': ['🎉', '🎊', '🎈', '🎁', '🏆', '⭐'],
        'OBJECTS': ['🔥', '💯', '💎', '🚀', '✨', '⚡']
    }
}

# ============================================================================
# NETWORK CONFIGURATION
# ============================================================================

NETWORK_CONFIG = {
    'PROTOCOL_VERSION': '1.0',
    'MESSAGE_ENCODING': 'utf-8',
    'CONNECTION_KEEPALIVE': True,
    'KEEPALIVE_INTERVAL': 30,  # seconds
    'SOCKET_FAMILY': 'IPv4',   # IPv4 or IPv6
    'SOCKET_TYPE': 'TCP'
}

# ============================================================================
# PERFORMANCE CONFIGURATION
# ============================================================================

PERFORMANCE_CONFIG = {
    'THREAD_POOL_SIZE': 10,
    'MESSAGE_QUEUE_SIZE': 1000,
    'DATABASE_POOL_SIZE': 5,
    'CACHE_SIZE': 100,
    'CACHE_TTL': 300,  # seconds
    'BATCH_SIZE': 50,
    'COMPRESSION': False
}

# ============================================================================
# Feature Flags
# ============================================================================

FEATURES = {
    'ENABLE_AUTHENTICATION': True,
    'ENABLE_ENCRYPTION': False,  # TODO: Implement
    'ENABLE_MESSAGE_HISTORY': True,
    'ENABLE_MULTIMEDIA': True,
    'ENABLE_NOTIFICATIONS': True,
    'ENABLE_TYPING_INDICATORS': False,  # TODO: Implement
    'ENABLE_MESSAGE_REACTIONS': False,  # TODO: Implement
    'ENABLE_USER_PRESENCE': True,
    'ENABLE_RATE_LIMITING': False,
    'ENABLE_MESSAGE_SEARCH': False  # TODO: Implement
}

# ============================================================================
# Get configuration by version
# ============================================================================

def get_server_config(version='advanced'):
    """Get server configuration for specified version."""
    if version.lower() == 'beginner':
        return BEGINNER_SERVER
    elif version.lower() == 'advanced':
        return ADVANCED_SERVER
    else:
        raise ValueError(f"Unknown version: {version}")

def get_client_config(version='advanced'):
    """Get client configuration for specified version."""
    if version.lower() == 'beginner':
        return BEGINNER_CLIENT
    elif version.lower() == 'advanced':
        return ADVANCED_CLIENT
    else:
        raise ValueError(f"Unknown version: {version}")

# ============================================================================
# Usage Examples
# ============================================================================

"""
# In your server code:
from config import get_server_config, SECURITY_CONFIG

config = get_server_config('advanced')
server_host = config['HOST']
server_port = config['PORT']

# In your client code:
from config import get_client_config

config = get_client_config('advanced')
server_host = config['SERVER_HOST']
server_port = config['SERVER_PORT']

# For database config:
from config import DATABASE_CONFIG

db_path = DATABASE_CONFIG['PATH']

# For security settings:
from config import SECURITY_CONFIG

min_pass_len = SECURITY_CONFIG['PASSWORD_MIN_LENGTH']
"""
