"""
Advanced Chat Application - Server
Handles multiple clients, chat rooms, authentication, and multimedia.
"""

import socket
import threading
import json
import os
import base64
from datetime import datetime
from pathlib import Path
from database.db import Database

class AdvancedChatServer:
    def __init__(self, host='localhost', port=5001):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.clients = {}  # {socket: username}
        self.rooms = {}    # {room_id: set of usernames}
        self.db = Database('chat_app.db')
        self.lock = threading.Lock()
        self.media_dir = Path('media')
        self.media_dir.mkdir(exist_ok=True)
        
    def start(self):
        """Start the advanced chat server."""
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(10)
            print(f"[ADVANCED SERVER] Started on {self.host}:{self.port}")
            
            while True:
                client_socket, address = self.server_socket.accept()
                print(f"[CONNECTION] New connection from {address}")
                
                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(client_socket, address)
                )
                client_thread.daemon = True
                client_thread.start()
                
        except Exception as e:
            print(f"[ERROR] Server error: {e}")
        finally:
            self.server_socket.close()
    
    def handle_client(self, client_socket, address):
        """Handle individual client connection."""
        username = None
        try:
            # Authentication phase
            while True:
                request = json.loads(client_socket.recv(1024).decode('utf-8'))
                action = request.get('action')
                
                if action == 'register':
                    success, message = self.db.register_user(
                        request['username'],
                        request['password'],
                        request['email']
                    )
                    client_socket.send(json.dumps({
                        'action': 'register_response',
                        'success': success,
                        'message': message
                    }).encode('utf-8'))
                    
                elif action == 'login':
                    if self.db.authenticate_user(request['username'], request['password']):
                        username = request['username']
                        with self.lock:
                            self.clients[client_socket] = username
                        
                        self.db.set_user_online(username, True)
                        client_socket.send(json.dumps({
                            'action': 'login_response',
                            'success': True,
                            'message': 'Login successful'
                        }).encode('utf-8'))
                        print(f"[LOGIN] {username} logged in")
                        break
                    else:
                        client_socket.send(json.dumps({
                            'action': 'login_response',
                            'success': False,
                            'message': 'Invalid credentials'
                        }).encode('utf-8'))
            
            # Main communication phase
            self.handle_authenticated_client(client_socket, username)
            
        except Exception as e:
            print(f"[ERROR] Client error: {e}")
        finally:
            if username:
                self.db.set_user_online(username, False)
                with self.lock:
                    if client_socket in self.clients:
                        del self.clients[client_socket]
            
            client_socket.close()
    
    def handle_authenticated_client(self, client_socket, username):
        """Handle requests from authenticated client."""
        while True:
            try:
                data = client_socket.recv(4096).decode('utf-8')
                if not data:
                    break
                
                request = json.loads(data)
                action = request.get('action')
                
                if action == 'get_rooms':
                    self.send_rooms(client_socket)
                
                elif action == 'create_room':
                    success, room_id = self.db.create_room(
                        request['room_name'],
                        username,
                        request.get('description', '')
                    )
                    client_socket.send(json.dumps({
                        'action': 'room_created',
                        'success': success,
                        'room_id': room_id if success else None
                    }).encode('utf-8'))
                
                elif action == 'join_room':
                    room_id = request['room_id']
                    if self.db.join_room(room_id, username):
                        with self.lock:
                            if room_id not in self.rooms:
                                self.rooms[room_id] = set()
                            self.rooms[room_id].add(username)
                        
                        # Get message history
                        messages = self.db.get_room_messages(room_id)
                        client_socket.send(json.dumps({
                            'action': 'joined_room',
                            'room_id': room_id,
                            'messages': messages
                        }).encode('utf-8'))
                        
                        # Notify others
                        self.broadcast_to_room(room_id, {
                            'action': 'user_joined',
                            'username': username
                        }, exclude=client_socket)
                
                elif action == 'send_message':
                    room_id = request['room_id']
                    message_type = request.get('type', 'text')
                    content = request['content']
                    
                    self.db.save_message(room_id, username, content, message_type)
                    
                    self.broadcast_to_room(room_id, {
                        'action': 'new_message',
                        'sender': username,
                        'content': content,
                        'type': message_type,
                        'timestamp': datetime.now().isoformat()
                    })
                
                elif action == 'send_emoji':
                    room_id = request['room_id']
                    emoji = request['emoji']
                    
                    self.db.save_message(room_id, username, emoji, 'emoji')
                    
                    self.broadcast_to_room(room_id, {
                        'action': 'new_message',
                        'sender': username,
                        'content': emoji,
                        'type': 'emoji',
                        'timestamp': datetime.now().isoformat()
                    })
                
                elif action == 'upload_media':
                    room_id = request['room_id']
                    filename = request['filename']
                    media_data = request['data']
                    
                    # Save media file
                    media_path = self.media_dir / filename
                    with open(media_path, 'wb') as f:
                        f.write(base64.b64decode(media_data))
                    
                    self.db.save_message(
                        room_id,
                        username,
                        f"Sent {filename}",
                        'media',
                        str(media_path)
                    )
                    
                    self.broadcast_to_room(room_id, {
                        'action': 'new_message',
                        'sender': username,
                        'content': f"Sent {filename}",
                        'type': 'media',
                        'filename': filename,
                        'timestamp': datetime.now().isoformat()
                    })
                
                elif action == 'get_room_members':
                    room_id = request['room_id']
                    members = self.db.get_room_members(room_id)
                    client_socket.send(json.dumps({
                        'action': 'room_members',
                        'members': members
                    }).encode('utf-8'))
                
                elif action == 'leave_room':
                    room_id = request['room_id']
                    self.db.leave_room(room_id, username)
                    
                    with self.lock:
                        if room_id in self.rooms:
                            self.rooms[room_id].discard(username)
                    
                    self.broadcast_to_room(room_id, {
                        'action': 'user_left',
                        'username': username
                    })
            
            except json.JSONDecodeError:
                print(f"[ERROR] Invalid JSON from {username}")
            except Exception as e:
                print(f"[ERROR] Message handling error: {e}")
                break
    
    def send_rooms(self, client_socket):
        """Send list of rooms to client."""
        rooms = self.db.get_all_rooms()
        client_socket.send(json.dumps({
            'action': 'rooms_list',
            'rooms': rooms
        }).encode('utf-8'))
    
    def broadcast_to_room(self, room_id, message, exclude=None):
        """Broadcast message to all clients in a room."""
        if room_id not in self.rooms:
            return
        
        with self.lock:
            for client_socket, username in self.clients.items():
                if username in self.rooms.get(room_id, set()):
                    if exclude and client_socket == exclude:
                        continue
                    try:
                        client_socket.send(json.dumps(message).encode('utf-8'))
                    except Exception as e:
                        print(f"[ERROR] Failed to broadcast: {e}")

if __name__ == "__main__":
    server = AdvancedChatServer(host='localhost', port=5001)
    try:
        server.start()
    except KeyboardInterrupt:
        print("\n[SERVER] Shutting down...")
