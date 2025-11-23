"""
Beginner Chat Application - Client
A simple text-based chat client using socket programming.
Connects to the chat server and allows real-time message exchange.
"""

import socket
import threading
import sys

class ChatClient:
    def __init__(self, host='localhost', port=5000):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.running = True
        
    def connect(self):
        """Connect to the chat server."""
        try:
            self.socket.connect((self.host, self.port))
            print("[CLIENT] Connected to server!")
            
            # Start threads for receiving and sending messages
            receive_thread = threading.Thread(target=self.receive_messages)
            receive_thread.daemon = True
            receive_thread.start()
            
            self.send_messages()
            
        except ConnectionRefusedError:
            print("[ERROR] Could not connect to server. Make sure server is running.")
        except Exception as e:
            print(f"[ERROR] Connection error: {e}")
        finally:
            self.running = False
            self.socket.close()
    
    def receive_messages(self):
        """Receive messages from server."""
        while self.running:
            try:
                message = self.socket.recv(1024).decode('utf-8')
                if message:
                    print(f"\n{message}", end='')
                    print("You: ", end='', flush=True)
                else:
                    break
            except Exception as e:
                if self.running:
                    print(f"\n[ERROR] Receive error: {e}")
                break
    
    def send_messages(self):
        """Send messages to server."""
        try:
            while self.running:
                message = input()
                if message:
                    self.socket.send(message.encode('utf-8'))
                    if message.lower() == 'exit':
                        print("[CLIENT] Disconnecting...")
                        self.running = False
                        break
        except KeyboardInterrupt:
            print("\n[CLIENT] Disconnecting...")
            self.running = False
        except Exception as e:
            print(f"[ERROR] Send error: {e}")
            self.running = False

if __name__ == "__main__":
    # Get host and port from command line arguments (optional)
    host = sys.argv[1] if len(sys.argv) > 1 else 'localhost'
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
    
    client = ChatClient(host=host, port=port)
    client.connect()
