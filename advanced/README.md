# Advanced Chat Application - Complete Guide

## Overview
A feature-rich chat application with GUI, authentication, multiple rooms, multimedia sharing, and database storage.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- tkinter (included with Python)

### 1. Start the Server
```bash
python server.py
```

Output:
```
[ADVANCED SERVER] Started on localhost:5001
```

### 2. Start Client(s)
In new terminal(s):
```bash
python client.py
```

A GUI window will open.

### 3. Register or Login
- **First time:** Register with username, password, and email
- **Subsequent times:** Login with your credentials

### 4. Start Chatting
- Create or join a room
- Send messages, emojis, or files
- Invite friends to the same room

## ✨ Features

### Authentication
- ✅ User registration with email
- ✅ Secure login system
- ✅ Password hashing (SHA-256)
- ✅ User online status tracking

### Chat Rooms
- ✅ Create unlimited chat rooms
- ✅ Join multiple rooms
- ✅ See room creator and description
- ✅ Real-time member list
- ✅ Room-based message organization

### Messaging
- ✅ Real-time message delivery
- ✅ Message history (persistent in database)
- ✅ Timestamped messages
- ✅ Formatted text display
- ✅ System notifications (user joined/left)

### Multimedia
- ✅ Send files (any format)
- ✅ Share images (PNG, JPG, GIF, BMP)
- ✅ Media storage and retrieval
- ✅ Automatic file organization

### User Experience
- ✅ 12 emoji quick buttons
- ✅ Intuitive 3-panel layout
- ✅ Message status indicators
- ✅ User-friendly dialogs

## 📐 Architecture

### System Components
```
┌──────────────────────────────────────────────────────┐
│              Client GUI (Tkinter)                     │
├──────────────────────────────────────────────────────┤
│  Rooms Panel  │  Messages Panel  │  Members Panel    │
└──────────────────────────────────────────────────────┘
         ↓  Socket Connection  ↑
┌──────────────────────────────────────────────────────┐
│     Advanced Chat Server (Multi-threaded)            │
├──────────────────────────────────────────────────────┤
│  Client Handler  │  Room Manager  │  Message Router  │
└──────────────────────────────────────────────────────┘
         ↓  Database Query  ↑
┌──────────────────────────────────────────────────────┐
│     SQLite Database (chat_app.db)                    │
├──────────────────────────────────────────────────────┤
│  Users | Rooms | Messages | Members | Room_Members  │
└──────────────────────────────────────────────────────┘
```

### File Structure
```
advanced/
├── server.py              # Main server
├── client.py              # GUI client
├── database/
│   └── db.py             # Database management
├── media/                # Downloaded/stored files
├── chat_app.db           # SQLite database
└── README.md             # This file
```

## 🎯 User Guide

### Registration

1. Launch `client.py`
2. Enter desired username
3. Enter strong password
4. Enter valid email address
5. Click "Register"
6. Confirmation message appears

**Username Requirements:**
- 3-20 characters
- Unique across system
- Alphanumeric and underscore allowed

**Password Requirements:**
- Minimum 6 characters
- Should be strong/unique
- Stored securely (hashed)

### Login

1. Launch `client.py`
2. Enter your username
3. Enter your password
4. Click "Login"
5. Wait for GUI to load

### Creating a Room

1. In main chat window, click "New Room"
2. Enter room name (must be unique)
3. Optionally add description
4. Click "Create"
5. New room appears in Rooms Panel

**Room Naming Tips:**
- Be descriptive (e.g., "Python Study Group")
- Use lowercase and hyphens (e.g., "project-team")
- Keep it relevant to purpose

### Joining a Room

1. Select room from "Rooms Panel" (left)
2. Click to select
3. Messages load automatically
4. Members list updates
5. Type and send messages

### Sending Messages

**Text Message:**
```
1. Select a room
2. Type in message input field
3. Press Enter or click "Send"
```

**Emoji Message:**
```
1. Click any emoji button (12 available)
😀 😂 😍 ❤️ 👍 🔥 😎 🎉 🚀 ✨ 💯 👏
2. Emoji sent immediately
```

**Send File:**
```
1. Click "Send File" button
2. Select file from computer
3. Confirm upload
4. File sent to room
```

**Send Image:**
```
1. Click "Send Image" button
2. Select image (PNG, JPG, GIF, BMP)
3. Confirm upload
4. Image accessible to room members
```

## 💾 Database

### Tables Overview

**Users Table**
```
- id: Unique identifier
- username: Login name (unique)
- password: Hashed password
- email: Contact email (unique)
- created_at: Registration timestamp
- avatar_path: Profile picture location
- online_status: 0 (offline) or 1 (online)
```

**Chat Rooms Table**
```
- id: Unique identifier
- room_name: Display name (unique)
- created_by: Creator's username
- created_at: Creation timestamp
- description: Room purpose/info
```

**Messages Table**
```
- id: Unique identifier
- room_id: Which room (foreign key)
- sender: Who sent it (foreign key)
- content: Message text/content
- message_type: 'text', 'emoji', or 'media'
- media_path: File location (if media)
- timestamp: When sent
```

**Room Members Table**
```
- id: Unique identifier
- room_id: Which room (foreign key)
- username: Member name (foreign key)
- joined_at: When they joined
```

### Data Persistence
- All messages stored permanently
- User accounts persist across sessions
- Chat history available for 100 most recent messages per room
- Media files stored in `media/` folder

## 🔌 Network Protocol

### JSON Message Format

**Client → Server**

Login:
```json
{
  "action": "login",
  "username": "alice",
  "password": "hashed_password"
}
```

Send Message:
```json
{
  "action": "send_message",
  "room_id": 1,
  "content": "Hello everyone!",
  "type": "text"
}
```

Join Room:
```json
{
  "action": "join_room",
  "room_id": 1
}
```

**Server → Client**

Message Received:
```json
{
  "action": "new_message",
  "sender": "bob",
  "content": "Hi there!",
  "type": "text",
  "timestamp": "2024-11-22T15:30:45.123456"
}
```

Rooms List:
```json
{
  "action": "rooms_list",
  "rooms": [
    {
      "id": 1,
      "name": "General",
      "creator": "admin",
      "description": "General chat",
      "created": "2024-11-22T10:00:00"
    }
  ]
}
```

## 🔒 Security

### Password Security
- Passwords hashed with SHA-256 before storage
- Never stored in plain text
- Verified securely on login

### Access Control
- Users must authenticate to join
- Can only see messages in joined rooms
- Each user has unique session

### Future Enhancements
```python
# Planned security features:
- SSL/TLS encryption for network traffic
- End-to-end encryption for messages
- Two-factor authentication (2FA)
- Rate limiting on login attempts
- Input validation and sanitization
- SQL injection prevention (prepared statements)
```

## ⚙️ Configuration

### Server Settings
Edit `server.py`:
```python
AdvancedChatServer(host='localhost', port=5001)
```

Change to:
```python
# For network access
AdvancedChatServer(host='0.0.0.0', port=5001)

# For custom port
AdvancedChatServer(host='localhost', port=8080)
```

### Client Settings
Edit `client.py`:
```python
# Default: localhost:5001
# Edit line in connect_to_server():
self.socket.connect(('localhost', 5001))

# Change to your server IP
self.socket.connect(('192.168.1.100', 5001))
```

### Database Location
Default: `chat_app.db` in advanced folder

To change in `database/db.py`:
```python
Database(db_path='path/to/database.db')
```

## 🐛 Troubleshooting

### Connection Issues

**"Could not connect to server"**
```
1. Ensure server is running (check terminal)
2. Check firewall allows port 5001
3. Try using 127.0.0.1 instead of localhost
4. Restart both server and client
```

**"Connection refused"**
```
1. Server process might have crashed
2. Check server terminal for errors
3. Restart server: Ctrl+C then python server.py
4. Check port 5001 is available: netstat -ano | findstr :5001
```

### Login Issues

**"Invalid credentials"**
```
1. Double-check username spelling
2. Ensure caps lock is not on for password
3. Try registering new account
4. Check database exists: chat_app.db
```

**"Username already exists" during registration**
```
1. Try different username
2. Usernames are case-sensitive
3. Check no spaces in username
```

### GUI Issues

**"GUI doesn't appear"**
```
1. Install tkinter: pip install tk
2. Check for Python errors in console
3. Try full path: python -m tkinter
```

**"Buttons not responding"**
```
1. Wait - server might be processing
2. Check connection status
3. Try sending simple message first
4. Restart both client and server
```

### Message Issues

**"Messages not appearing"**
```
1. Check room is selected (highlighted)
2. Ensure you're connected (status bar shows username)
3. Verify other users are in same room
4. Check for errors in server terminal
```

**"File upload fails"**
```
1. Ensure file exists and readable
2. Check file size (limit network bandwidth)
3. Verify media/ folder exists
4. Try with smaller file first
```

### Database Issues

**"Database locked error"**
```
1. Close all client instances
2. Exit server (Ctrl+C)
3. Delete chat_app.db (will recreate fresh)
4. Restart server and client
```

**"Tables don't exist"**
```
1. Database auto-creates on first run
2. Delete chat_app.db and restart
3. Check you're running from correct directory
```

## 📊 Performance

### Optimization Tips

1. **Message History Limit**
   - Currently loads last 100 messages
   - Adjust in `get_room_messages(limit=100)`

2. **Connection Pooling**
   - Server handles 10 concurrent connections
   - Edit: `server_socket.listen(10)`

3. **Database Indexes**
   - Add for frequently searched columns:
   ```sql
   CREATE INDEX idx_room_id ON messages(room_id);
   CREATE INDEX idx_username ON users(username);
   ```

4. **Threading**
   - Server uses thread per client
   - Efficient for moderate load
   - Consider async for 100+ concurrent users

### Scalability Recommendations

For 1000+ users:
- Implement Redis for caching
- Use async/await with asyncio
- Add load balancer (nginx)
- Consider microservices architecture

## 🎓 Learning Outcomes

After using this application, you'll understand:

**Networking:**
- TCP socket programming
- Client-server architecture
- JSON protocol design
- Multi-threaded server

**Databases:**
- SQLite database design
- CRUD operations
- Schema design
- Query optimization

**GUI:**
- Tkinter widgets and layouts
- Event-driven programming
- Threading in GUI applications
- User interface design

**Security:**
- Password hashing
- Authentication systems
- Access control
- Data persistence

**Software Engineering:**
- Object-oriented design
- Code organization
- Error handling
- Testing strategies

## 🚀 Extension Ideas

### Quick Extensions
1. Add user typing indicators
2. Implement message reactions
3. Add read receipts
4. Create user profiles

### Medium Extensions
1. Voice messaging
2. User avatars/profiles
3. Message search
4. User blocking

### Advanced Extensions
1. Video calling
2. Bot integration
3. Message encryption
4. Third-party OAuth login
5. Mobile app
6. Browser-based client

## 📞 Support

Common issues and solutions above. For other problems:
1. Check server console for errors
2. Review chat_app.db for data integrity
3. Check firewall and port availability
4. Ensure Python and dependencies installed correctly

## 📝 License

Educational use only.

---

**Status:** Complete and fully functional
**Last Updated:** November 22, 2024
**Version:** 1.0
