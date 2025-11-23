# Chat Application - Complete Guide

A comprehensive Python-based chat application with both beginner (CLI) and advanced (GUI) versions featuring real-time messaging, user authentication, multimedia sharing, and more.

## 📁 Project Structure

```
chat application/
├── beginner/
│   ├── server.py          # Basic CLI server
│   ├── client.py          # Basic CLI client
│   └── README.md          # Beginner guide
│
├── advanced/
│   ├── server.py          # Advanced server with features
│   ├── client.py          # GUI client with Tkinter
│   ├── database/
│   │   └── db.py          # Database management
│   ├── media/             # Folder for stored media
│   └── README.md          # Advanced guide
│
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
```bash
cd chat application
```

2. **Install required packages:**
```bash
pip install -r requirements.txt
```

## 📚 Beginner Version - CLI Chat

### Overview
A simple text-based chat application using socket programming. Perfect for learning networking concepts.

### Features
- Real-time message exchange between multiple clients
- Simple command-line interface
- Server manages multiple client connections
- Automatic join/leave notifications
- Timestamped messages

### How to Run

1. **Start the server** (Terminal 1):
```bash
cd beginner
python server.py
```

Expected output:
```
[SERVER] Started on localhost:5000
[SERVER] Waiting for connections...
```

2. **Start client(s)** (Terminal 2, 3, etc.):
```bash
cd beginner
python client.py
```

Or with custom host/port:
```bash
python client.py 192.168.1.100 5000
```

3. **Usage:**
   - Enter your username when prompted
   - Type messages and press Enter to send
   - Type `exit` to quit the chat

### Example Session

**Terminal 1 (Server):**
```
[SERVER] Started on localhost:5000
[SERVER] Waiting for connections...
[CONNECTION] Alice connected from ('127.0.0.1', 54321)
[09:15:45] Alice: Hello everyone!
[CONNECTION] Bob connected from ('127.0.0.1', 54322)
[09:15:50] Bob: Hi Alice!
```

**Terminal 2 (Alice):**
```
Welcome to Chat Server!
Enter your name: Alice
Welcome Alice! Type 'exit' to quit.
[09:15:40] Alice joined the chat!
Hello everyone!
[09:15:50] [09:15:50] Bob: Hi Alice!
```

**Terminal 3 (Bob):**
```
Welcome to Chat Server!
Enter your name: Bob
Welcome Bob! Type 'exit' to quit.
[09:15:45] Alice: Hello everyone!
[09:15:50] Bob joined the chat!
Hi Alice!
```

## 🎨 Advanced Version - GUI Chat

### Overview
A feature-rich chat application with graphical interface using Tkinter. Includes authentication, multiple rooms, multimedia sharing, and more.

### Features

#### Authentication
- User registration with username, password, and email
- Secure login system
- Password hashing (SHA-256)
- User online status tracking

#### Chat Rooms
- Create and join multiple chat rooms
- Room descriptions and creator information
- Real-time member list
- Join/leave notifications

#### Messaging
- Real-time message delivery
- Message history (stored in SQLite database)
- Timestamped messages
- Text formatting with user/system message colors

#### Multimedia
- Send and receive files
- Image sharing with preview support
- Media storage and retrieval
- File download functionality

#### Emojis & Expressions
- Quick emoji buttons (12 popular emojis)
- 😀 😂 😍 ❤️ 👍 🔥 😎 🎉 🚀 ✨ 💯 👏
- Send emojis as separate messages

#### Database
- SQLite for persistent storage
- User authentication data
- Chat room information
- Message history
- Room membership tracking

### How to Run

1. **Start the server** (Terminal 1):
```bash
cd advanced
python server.py
```

Expected output:
```
[ADVANCED SERVER] Started on localhost:5001
```

2. **Start client(s)** (Terminal 2, 3, etc.):
```bash
cd advanced
python client.py
```

A GUI window will open.

3. **Registration:**
   - Enter a username, password, and email
   - Click "Register" button
   - You'll see a success message

4. **Login:**
   - Enter your credentials
   - Click "Login" button
   - You'll be connected to the chat interface

5. **Using the Chat Interface:**

   **Rooms Panel (Left):**
   - Click "New Room" to create a chat room
   - Click "Refresh" to reload available rooms
   - Click on any room to join and view messages

   **Messages Panel (Middle):**
   - Type messages in the input field
   - Press Enter or click "Send" to send messages
   - Use emoji buttons for quick reactions
   - Click "Send File" to share files
   - Click "Send Image" to share images

   **Members Panel (Right):**
   - Shows all current members in the selected room
   - Updates in real-time when users join/leave

### GUI Interface Description

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Advanced Chat Application                         │
├──────────────────┬────────────────────────────────┬─────────────────┤
│ Chat Rooms       │          Messages              │    Members      │
│ ─────────────────│──────────────────────────────  │                 │
│ [New Room]       │ [09:15] Alice: Hello!          │ Alice ✓         │
│ [Refresh]        │ [09:15] Bob: Hi Alice!         │ Bob ✓           │
│                  │ [09:16] Alice: How are you?    │                 │
│ General (Admin)  │ ✓ Bob joined the room          │                 │
│ Gaming           │                                │                 │
│ Study Group      │ [Message Input]                │                 │
│ Random Chat      │ [Send] [😀] [😂] [👍]         │                 │
│                  │ [Send File] [Send Image]       │                 │
│                  │                                │                 │
│                  │ Status: Logged in as Alice     │                 │
└──────────────────┴────────────────────────────────┴─────────────────┘
```

### Database Schema

**Users Table:**
```sql
- id (INTEGER, PRIMARY KEY)
- username (TEXT, UNIQUE)
- password (TEXT, hashed)
- email (TEXT, UNIQUE)
- created_at (TIMESTAMP)
- avatar_path (TEXT)
- online_status (INTEGER)
```

**Chat Rooms Table:**
```sql
- id (INTEGER, PRIMARY KEY)
- room_name (TEXT, UNIQUE)
- created_by (TEXT, FOREIGN KEY)
- created_at (TIMESTAMP)
- description (TEXT)
```

**Messages Table:**
```sql
- id (INTEGER, PRIMARY KEY)
- room_id (INTEGER, FOREIGN KEY)
- sender (TEXT, FOREIGN KEY)
- content (TEXT)
- message_type (TEXT: 'text', 'emoji', 'media')
- media_path (TEXT)
- timestamp (TIMESTAMP)
```

**Room Members Table:**
```sql
- id (INTEGER, PRIMARY KEY)
- room_id (INTEGER, FOREIGN KEY)
- username (TEXT, FOREIGN KEY)
- joined_at (TIMESTAMP)
```

## 🔧 Configuration

### Server Settings

**Beginner (server.py):**
```python
server = ChatServer(host='localhost', port=5000)
```

**Advanced (server.py):**
```python
server = AdvancedChatServer(host='localhost', port=5001)
```

### Client Settings

**Beginner (client.py):**
```python
client = ChatClient(host='localhost', port=5000)
```

**Advanced (client.py):**
```python
# Connection happens automatically to localhost:5001
```

## 📝 Network Protocol

### Beginner - Plain Text Protocol
```
Client → Server: Username
Server → Client: Welcome message
Client → Server: Message text
Server → Client: Formatted message (all clients)
```

### Advanced - JSON Protocol

**Login Request:**
```json
{
  "action": "login",
  "username": "alice",
  "password": "password123"
}
```

**Send Message:**
```json
{
  "action": "send_message",
  "room_id": 1,
  "content": "Hello everyone!",
  "type": "text"
}
```

**Broadcast Response:**
```json
{
  "action": "new_message",
  "sender": "alice",
  "content": "Hello everyone!",
  "type": "text",
  "timestamp": "2024-11-22T09:15:30.123456"
}
```

## 🔒 Security Features

### Password Security
- SHA-256 hashing for password storage
- Never storing plain-text passwords
- Secure comparison for authentication

### Data Protection
- JSON-based message protocol
- User authentication requirement
- Room-based access control

### Future Enhancements
- SSL/TLS encryption for network traffic
- End-to-end encryption for messages
- Two-factor authentication (2FA)
- API rate limiting
- Input validation and sanitization

## ⚙️ Troubleshooting

### Connection Issues
**Problem:** "Could not connect to server"
- Solution: Ensure server is running in another terminal
- Check if port 5000/5001 is available
- Try using `localhost` or `127.0.0.1`

### Database Errors
**Problem:** SQLite database locked
- Solution: Close any other instances of the application
- Delete `chat_app.db` and restart (will create fresh database)

### GUI Issues
**Problem:** GUI window doesn't appear
- Solution: Ensure Tkinter is installed (`pip install tk`)
- Try running with: `python -m tkinter` (test Tkinter)

### Message Not Appearing
**Problem:** Messages sent but not visible
- Solution: Ensure room is selected before sending
- Check that other users have joined the same room
- Verify server is broadcasting messages

## 🎓 Learning Concepts

### Beginner Version
1. **Socket Programming:** TCP/IP communication
2. **Threading:** Concurrent client handling
3. **Network Protocols:** Client-server model
4. **Synchronization:** Thread locks for data safety

### Advanced Version
1. **GUI Development:** Tkinter widgets and events
2. **Database Design:** SQLite schema and queries
3. **Authentication:** Password hashing and verification
4. **JSON Protocol:** Structured data exchange
5. **File Handling:** Binary file transmission
6. **Real-time Systems:** Event-driven programming

## 📦 Dependencies

### Core
- Python 3.8+
- tkinter (included with Python)
- sqlite3 (included with Python)

### Optional
- For enhanced features: `cryptography` (encryption)
- For better GUI: `PyQt5` or `PySimpleGUI`

## 🚀 Deployment

### Local Network
```bash
# Change localhost to your server IP
# In client code or command line:
python client.py 192.168.1.100 5000
```

### Docker (Optional)
Create a `Dockerfile` for containerized deployment:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 5000 5001
CMD ["python", "server.py"]
```

## 📈 Scalability Considerations

1. **Load Balancing:** Use multiple server instances
2. **Database Optimization:** Add indexes to frequently queried columns
3. **Message Caching:** Implement Redis for session management
4. **Connection Pooling:** Limit concurrent connections
5. **Async I/O:** Consider using `asyncio` for better performance

## 🤝 Contributing

Feel free to extend this project:
- Add voice/video calling
- Implement message reactions
- Add user profiles and avatars
- Create mobile apps
- Add bot integration
- Implement message search

## 📄 License

This project is provided for educational purposes.

## ❓ FAQ

**Q: Can I run multiple servers?**
A: Yes, change the port numbers for each server instance.

**Q: Is my chat history saved?**
A: Yes, in the advanced version. SQLite stores all messages.

**Q: Can I add more emojis?**
A: Yes, edit the `self.emojis` list in the client code.

**Q: How do I backup my chat history?**
A: Copy the `chat_app.db` file to a safe location.

**Q: Can I use this over the internet?**
A: Yes, but add encryption first. Use firewall rules carefully.

---

**Created:** November 22, 2025  
**Status:** Complete with both beginner and advanced versions
