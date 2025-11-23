"""
Beginner Chat Application - Server
A simple text-based chat server using socket programming.
Allows multiple clients to connect and exchange messages in real-time.
"""

import socket
import threading
import time
from datetime import datetime

class ChatServer:
    def __init__(self, host='localhost', port=5000):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.clients = []
        self.client_names = {}
        self.lock = threading.Lock()
        
    def start(self):
        """Start the chat server."""
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            print(f"[SERVER] Started on {self.host}:{self.port}")
            print("[SERVER] Waiting for connections...")
            
            while True:
                client_socket, address = self.server_socket.accept()
                with self.lock:
                    self.clients.append(client_socket)
                
                # Start a new thread for each client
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
        client_name = None
        try:
            # Receive client name
            client_socket.send("Welcome to Chat Server!\nEnter your name: ".encode())
            client_name = client_socket.recv(1024).decode('utf-8').strip()
            
            with self.lock:
                self.client_names[client_socket] = client_name
            
            # Notify all clients
            timestamp = datetime.now().strftime("%H:%M:%S")
            message = f"[{timestamp}] {client_name} joined the chat!"
            self.broadcast(message, client_socket)
            
            print(f"[CONNECTION] {client_name} connected from {address}")
            client_socket.send(f"Welcome {client_name}! Type 'exit' to quit.\n".encode())
            
            # Receive messages
            while True:
                message = client_socket.recv(1024).decode('utf-8').strip()
                
                if not message:
                    continue
                
                if message.lower() == 'exit':
                    break
                
                # Format message with timestamp
                timestamp = datetime.now().strftime("%H:%M:%S")
                formatted_message = f"[{timestamp}] {client_name}: {message}"
                
                # Broadcast to all clients
                self.broadcast(formatted_message, client_socket)
                print(formatted_message)
        
        except Exception as e:
            print(f"[ERROR] Client error: {e}")
        
        finally:
            # Client disconnected
            with self.lock:
                if client_socket in self.clients:
                    self.clients.remove(client_socket)
                if client_socket in self.client_names:
                    name = self.client_names.pop(client_socket)
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    message = f"[{timestamp}] {name} left the chat!"
                    self.broadcast(message)
                    print(f"[DISCONNECTION] {name} disconnected")
            
            client_socket.close()
    
    def broadcast(self, message, sender_socket=None):
        """Send message to all connected clients."""
        with self.lock:
            for client_socket in self.clients:
                try:
                    # Send to all clients including sender
                    client_socket.send((message + "\n").encode())
                except Exception as e:
                    print(f"[ERROR] Failed to send message: {e}")

if __name__ == "__main__":
    server = ChatServer(host='localhost', port=5000)
    try:
        server.start()
    except KeyboardInterrupt:
        print("\n[SERVER] Shutting down...")
