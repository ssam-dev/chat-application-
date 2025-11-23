# Deployment and Scaling Guide

## Table of Contents
1. [Local Deployment](#local-deployment)
2. [Network Deployment](#network-deployment)
3. [Server Deployment](#server-deployment)
4. [Docker Deployment](#docker-deployment)
5. [Performance Optimization](#performance-optimization)
6. [Security Hardening](#security-hardening)
7. [Monitoring and Maintenance](#monitoring-and-maintenance)
8. [Troubleshooting](#troubleshooting)

---

## Local Deployment

### Quick Start (Development)

```bash
# 1. Install Python 3.8+
# 2. Clone/Download project
# 3. Navigate to project root
cd chat\ application

# 4. Run installation
python install.py

# 5. Start beginner version (Terminal 1)
cd beginner
python server.py

# 6. Start clients (Terminal 2, 3, etc.)
python client.py
```

### Installation Verification

```bash
# Run diagnostics
python test_setup.py

# Expected output:
# ✓ Python version - Compatible
# ✓ Required modules - All available
# ✓ Ports available
# ✓ File structure - Complete
```

---

## Network Deployment

### Setup for Local Network Chat

#### Step 1: Find Server Machine IP

**Windows:**
```powershell
ipconfig
# Look for "IPv4 Address" under your network adapter
# Example: 192.168.1.100
```

**Mac/Linux:**
```bash
ifconfig
# Look for inet address
# Example: 192.168.1.100
```

#### Step 2: Configure Server

Edit `advanced/server.py`:

```python
# Change from:
AdvancedChatServer(host='localhost', port=5001)

# To:
AdvancedChatServer(host='0.0.0.0', port=5001)  # Listen on all interfaces
```

Edit `advanced/client.py`:

```python
# Find connect_to_server() method and change:
self.socket.connect(('localhost', 5001))

# To:
self.socket.connect(('192.168.1.100', 5001))  # Your server IP
```

#### Step 3: Firewall Configuration

**Windows:**
```powershell
# Allow port 5001 through firewall
netsh advfirewall firewall add rule name="Chat App" dir=in action=allow protocol=tcp localport=5001

# Verify
netsh advfirewall firewall show rule name="Chat App"
```

**Mac:**
```bash
# System Preferences → Security & Privacy → Firewall Options
# Add Python to allowed apps
```

**Linux:**
```bash
# UFW (Ubuntu)
sudo ufw allow 5001/tcp

# Firewalld (CentOS/RHEL)
sudo firewall-cmd --add-port=5001/tcp --permanent
sudo firewall-cmd --reload
```

#### Step 4: Start Server and Clients

```bash
# On server machine:
cd advanced
python server.py

# On client machines:
cd advanced
python client.py
# GUI connects to server IP automatically
```

### Troubleshooting Network Connection

```bash
# Test connectivity from client:
python -c "import socket; s = socket.socket(); s.connect(('192.168.1.100', 5001)); print('Connected!')"

# If failed, check:
# 1. Is server running? (check terminal)
# 2. Is firewall allowing port 5001?
# 3. Are machines on same network?
# 4. Did you update client IP in code?
```

---

## Server Deployment

### Linux Server Setup (Ubuntu/Debian)

#### Prerequisites
```bash
sudo apt-get update
sudo apt-get install python3.9 python3-pip python3-tk
```

#### Installation
```bash
# Clone project
git clone <repository-url> chat-app
cd chat-app

# Install Python packages
pip3 install -r requirements.txt

# Run installation
python3 install.py

# Test setup
python3 test_setup.py
```

#### Create System Service (Ubuntu)

Create `/etc/systemd/system/chat-server.service`:

```ini
[Unit]
Description=Chat Application Server
After=network.target

[Service]
Type=simple
User=chatapp
WorkingDirectory=/home/chatapp/chat-app/advanced
ExecStart=/usr/bin/python3 /home/chatapp/chat-app/advanced/server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start service:
```bash
sudo systemctl enable chat-server
sudo systemctl start chat-server
sudo systemctl status chat-server

# View logs
sudo journalctl -u chat-server -f
```

#### Nginx Reverse Proxy (Optional)

For web-based clients, set up Nginx:

```nginx
upstream chat_backend {
    server localhost:5001;
}

server {
    listen 80;
    server_name chat.example.com;

    location / {
        proxy_pass http://chat_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Windows Server Setup

#### Installation
```powershell
# Download Python 3.9+
# Install with "Add Python to PATH" option enabled

# Clone/Download project
cd C:\Apps\chat-app

# Install
pip install -r requirements.txt
python install.py

# Test
python test_setup.py
```

#### Create Scheduled Task

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger to "At system startup"
4. Set action to "Start a program"
5. Program: `C:\Python39\python.exe`
6. Arguments: `C:\Apps\chat-app\advanced\server.py`

### macOS Server Setup

#### Installation
```bash
# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Clone project
git clone <repository-url> chat-app
cd chat-app

# Install
pip install -r requirements.txt
python install.py

# Test
python test_setup.py
```

#### Create LaunchAgent

Create `~/Library/LaunchAgents/com.chat.server.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.chat.server</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/python3</string>
        <string>/Users/username/chat-app/advanced/server.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
</dict>
</plist>
```

Load the agent:
```bash
launchctl load ~/Library/LaunchAgents/com.chat.server.plist
```

---

## Docker Deployment

### Dockerfile

Create `Dockerfile` in project root:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000 5001

# Default to advanced version
CMD ["python", "advanced/server.py"]
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  chat-server:
    build: .
    ports:
      - "5001:5001"
    environment:
      - SERVER_HOST=0.0.0.0
      - SERVER_PORT=5001
    volumes:
      - ./advanced/media:/app/advanced/media
      - ./advanced/chat_app.db:/app/advanced/chat_app.db
    restart: always

  chat-client:
    build: .
    ports:
      - "5002:5002"
    environment:
      - SERVER_HOST=chat-server
      - SERVER_PORT=5001
    depends_on:
      - chat-server
```

### Running with Docker

```bash
# Build image
docker build -t chat-app .

# Run server
docker run -d -p 5001:5001 --name chat-server chat-app

# Run client
docker run -it -p 8000:8000 --link chat-server:server chat-app python advanced/client.py

# View logs
docker logs chat-server

# Stop containers
docker-compose down
```

---

## Performance Optimization

### Database Optimization

Add indexes for frequently queried columns:

```python
# In database/db.py, after creating tables:
conn = sqlite3.connect(self.db_path)
cursor = conn.cursor()

# Create indexes
cursor.execute('CREATE INDEX IF NOT EXISTS idx_username ON users(username)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_room_id ON messages(room_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_sender ON messages(sender)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_room_members ON room_members(room_id)')

conn.commit()
conn.close()
```

### Connection Pooling

Edit `config.py`:

```python
PERFORMANCE_CONFIG = {
    'THREAD_POOL_SIZE': 20,      # Increased from 10
    'MESSAGE_QUEUE_SIZE': 2000,  # Increased from 1000
    'DATABASE_POOL_SIZE': 10,    # Increased from 5
}
```

### Message Compression

In advanced server, enable compression:

```python
import zlib

# In broadcast method:
message_bytes = json.dumps(message).encode('utf-8')
compressed = zlib.compress(message_bytes)
client_socket.send(compressed)

# In client receive:
compressed = client_socket.recv(4096)
message_bytes = zlib.decompress(compressed)
message = json.loads(message_bytes.decode('utf-8'))
```

### Caching

Implement Redis caching:

```bash
# Install Redis
# Windows: Download from https://github.com/microsoftarchive/redis/releases
# Linux: sudo apt-get install redis-server
# Mac: brew install redis

# Install Python client
pip install redis

# Use in code:
import redis
cache = redis.Redis(host='localhost', port=6379, db=0)

# Cache user data
cache.setex(f"user:{username}", 3600, json.dumps(user_data))

# Get from cache
user_data = json.loads(cache.get(f"user:{username}"))
```

---

## Security Hardening

### SSL/TLS Encryption

Enable HTTPS for network communication:

```python
import ssl

# Server
context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain('server.crt', 'server.key')
ssl_socket = context.wrap_socket(server_socket, server_side=True)

# Client
context = ssl.create_default_context()
ssl_socket = context.wrap_socket(client_socket)
```

### Password Policy

Edit `utils.py`:

```python
def validate_password(password):
    """Enhanced password validation."""
    if len(password) < 12:
        return False, "Password must be at least 12 characters"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain uppercase letter"
    
    if not re.search(r'[0-9]', password):
        return False, "Password must contain number"
    
    if not re.search(r'[!@#$%^&*]', password):
        return False, "Password must contain special character"
    
    return True, "Valid password"
```

### Rate Limiting

Implement rate limiting:

```python
from collections import defaultdict
from datetime import datetime, timedelta

class RateLimiter:
    def __init__(self, max_attempts=5, window=60):
        self.max_attempts = max_attempts
        self.window = window
        self.attempts = defaultdict(list)
    
    def is_allowed(self, identifier):
        now = datetime.now()
        # Remove old attempts
        self.attempts[identifier] = [
            t for t in self.attempts[identifier]
            if now - t < timedelta(seconds=self.window)
        ]
        
        if len(self.attempts[identifier]) < self.max_attempts:
            self.attempts[identifier].append(now)
            return True
        return False
```

### Input Validation

All inputs must be validated:

```python
from utils import validate_username, validate_email, validate_password

# Always validate before processing
is_valid, msg = validate_username(username)
if not is_valid:
    raise ValueError(msg)
```

---

## Monitoring and Maintenance

### Server Monitoring

Create `monitor.py`:

```python
import psutil
import sqlite3
from datetime import datetime

def get_server_stats():
    """Get server statistics."""
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    return {
        'timestamp': datetime.now().isoformat(),
        'cpu_percent': cpu_percent,
        'memory_percent': memory.percent,
        'disk_percent': disk.percent,
        'connections': len(psutil.net_connections())
    }

def get_database_stats(db_path):
    """Get database statistics."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM messages")
    message_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM chat_rooms")
    room_count = cursor.fetchone()[0]
    
    conn.close()
    
    return {
        'users': user_count,
        'messages': message_count,
        'rooms': room_count
    }

# Run monitoring
if __name__ == "__main__":
    stats = get_server_stats()
    db_stats = get_database_stats('advanced/chat_app.db')
    
    print(f"Server Stats: {stats}")
    print(f"Database Stats: {db_stats}")
```

### Backup and Recovery

```bash
# Backup database (Linux)
cp advanced/chat_app.db backups/chat_app_$(date +%Y%m%d_%H%M%S).db

# Backup media
tar -czf backups/media_$(date +%Y%m%d_%H%M%S).tar.gz advanced/media/

# Restore database
cp backups/chat_app_20241122_100000.db advanced/chat_app.db
```

### Log Management

Configure logging in `config.py`:

```python
LOGGING_CONFIG = {
    'LEVEL': 'INFO',
    'FORMAT': '[%(asctime)s] %(levelname)s - %(message)s',
    'LOG_FILE': 'logs/chat_app.log',
    'MAX_LOG_SIZE': 10 * 1024 * 1024,  # 10 MB
    'BACKUP_COUNT': 5,
}
```

---

## Troubleshooting

### Common Deployment Issues

**Issue: "Port already in use"**
```bash
# Find process using port 5001
lsof -i :5001  # Mac/Linux
netstat -ano | findstr :5001  # Windows

# Kill process
kill -9 <PID>  # Mac/Linux
taskkill /PID <PID> /F  # Windows
```

**Issue: Database locked**
```bash
# Close all client connections
# Delete chat_app.db (will recreate)
rm advanced/chat_app.db
```

**Issue: Permission denied (Linux)**
```bash
chmod +x advanced/server.py
chmod +x advanced/client.py
sudo chown -R username:username /path/to/chat-app
```

**Issue: No module named 'tkinter'**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS
brew install python-tk
```

---

## Performance Tuning Checklist

- [ ] Database indexes created
- [ ] Connection pooling configured
- [ ] Message compression enabled (if needed)
- [ ] Caching layer implemented
- [ ] SSL/TLS enabled for production
- [ ] Rate limiting configured
- [ ] Monitoring set up
- [ ] Backup schedule established
- [ ] Load testing completed
- [ ] Documentation updated

---

**Last Updated:** November 22, 2024
