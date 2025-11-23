"""
Advanced Chat Application - GUI Client
Feature-rich chat client with Tkinter GUI.
Includes authentication, multiple rooms, media sharing, and emojis.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import socket
import threading
import json
import base64
from datetime import datetime
from pathlib import Path
import webbrowser

class AdvancedChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Chat Application")
        self.root.geometry("900x700")
        
        self.socket = None
        self.username = None
        self.current_room_id = None
        self.connected = False
        self.media_dir = Path('downloaded_media')
        self.media_dir.mkdir(exist_ok=True)
        
        # Common emojis
        self.emojis = ['😀', '😂', '😍', '❤️', '👍', '🔥', '😎', '🎉', '🚀', '✨', '💯', '👏']
        
        self.create_auth_screen()
        
    def create_auth_screen(self):
        """Create login/register screen."""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        title = ttk.Label(frame, text="Chat Application", font=("Arial", 20, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=20)
        
        ttk.Label(frame, text="Username:").grid(row=1, column=0, sticky=tk.W, pady=5)
        username_entry = ttk.Entry(frame, width=30)
        username_entry.grid(row=1, column=1, pady=5)
        
        ttk.Label(frame, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=30, show="*")
        password_entry.grid(row=2, column=1, pady=5)
        
        ttk.Label(frame, text="Email:").grid(row=3, column=0, sticky=tk.W, pady=5)
        email_entry = ttk.Entry(frame, width=30)
        email_entry.grid(row=3, column=1, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        ttk.Button(
            button_frame,
            text="Login",
            command=lambda: self.login(username_entry.get(), password_entry.get())
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Register",
            command=lambda: self.register(
                username_entry.get(),
                password_entry.get(),
                email_entry.get()
            )
        ).pack(side=tk.LEFT, padx=5)
    
    def connect_to_server(self):
        """Connect to chat server."""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect(('localhost', 5001))
            self.connected = True
            
            # Start receiving thread
            recv_thread = threading.Thread(target=self.receive_messages, daemon=True)
            recv_thread.start()
            
            return True
        except Exception as e:
            messagebox.showerror("Connection Error", f"Could not connect to server: {e}")
            return False
    
    def send_request(self, request):
        """Send JSON request to server."""
        try:
            self.socket.send(json.dumps(request).encode('utf-8'))
        except Exception as e:
            messagebox.showerror("Send Error", f"Failed to send request: {e}")
    
    def receive_messages(self):
        """Receive messages from server."""
        while self.connected:
            try:
                data = self.socket.recv(4096).decode('utf-8')
                if not data:
                    break
                
                response = json.loads(data)
                action = response.get('action')
                
                if action == 'login_response':
                    if response.get('success'):
                        self.root.after(0, self.create_chat_screen)
                    else:
                        self.root.after(0, lambda: messagebox.showerror(
                            "Login Failed",
                            response.get('message', 'Login failed')
                        ))
                
                elif action == 'register_response':
                    if response.get('success'):
                        self.root.after(0, lambda: messagebox.showinfo(
                            "Success",
                            "Registration successful! Please log in."
                        ))
                    else:
                        self.root.after(0, lambda: messagebox.showerror(
                            "Registration Failed",
                            response.get('message', 'Registration failed')
                        ))
                
                elif action == 'rooms_list':
                    self.root.after(0, lambda: self.update_rooms_list(response.get('rooms', [])))
                
                elif action == 'room_created':
                    if response.get('success'):
                        self.root.after(0, lambda: messagebox.showinfo(
                            "Success",
                            "Room created successfully!"
                        ))
                        self.send_request({'action': 'get_rooms'})
                
                elif action == 'joined_room':
                    self.current_room_id = response.get('room_id')
                    messages = response.get('messages', [])
                    self.root.after(0, lambda: self.display_messages(messages))
                
                elif action == 'new_message':
                    self.root.after(0, lambda: self.display_message(response))
                
                elif action == 'user_joined':
                    username = response.get('username')
                    self.root.after(0, lambda: self.add_system_message(
                        f"✓ {username} joined the room"
                    ))
                
                elif action == 'user_left':
                    username = response.get('username')
                    self.root.after(0, lambda: self.add_system_message(
                        f"✗ {username} left the room"
                    ))
                
                elif action == 'room_members':
                    members = response.get('members', [])
                    self.root.after(0, lambda: self.update_members_list(members))
            
            except json.JSONDecodeError:
                continue
            except Exception as e:
                if self.connected:
                    print(f"Receive error: {e}")
                break
    
    def login(self, username, password):
        """Attempt login."""
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter username and password")
            return
        
        if not self.connect_to_server():
            return
        
        self.username = username
        self.send_request({
            'action': 'login',
            'username': username,
            'password': password
        })
    
    def register(self, username, password, email):
        """Attempt registration."""
        if not username or not password or not email:
            messagebox.showwarning("Input Error", "Please fill all fields")
            return
        
        if not self.connect_to_server():
            return
        
        self.send_request({
            'action': 'register',
            'username': username,
            'password': password,
            'email': email
        })
    
    def create_chat_screen(self):
        """Create main chat interface."""
        self.clear_window()
        self.root.geometry("1000x700")
        
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Rooms panel (left)
        rooms_frame = ttk.LabelFrame(main_frame, text="Chat Rooms", padding="10")
        rooms_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=5, pady=5)
        
        ttk.Button(
            rooms_frame,
            text="New Room",
            command=self.create_room_dialog
        ).pack(fill=tk.X, pady=5)
        
        ttk.Button(
            rooms_frame,
            text="Refresh",
            command=lambda: self.send_request({'action': 'get_rooms'})
        ).pack(fill=tk.X, pady=5)
        
        # Rooms listbox
        scrollbar = ttk.Scrollbar(rooms_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.rooms_listbox = tk.Listbox(
            rooms_frame,
            width=25,
            height=20,
            yscrollcommand=scrollbar.set
        )
        self.rooms_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.rooms_listbox.bind('<<ListboxSelect>>', self.on_room_selected)
        scrollbar.config(command=self.rooms_listbox.yview)
        
        # Chat panel (middle)
        chat_frame = ttk.LabelFrame(main_frame, text="Messages", padding="10")
        chat_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Messages display
        self.messages_text = scrolledtext.ScrolledText(
            chat_frame,
            height=20,
            width=50,
            state=tk.DISABLED,
            wrap=tk.WORD
        )
        self.messages_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Configure text tags for styling
        self.messages_text.tag_configure('system', foreground='gray', font=('Arial', 9, 'italic'))
        self.messages_text.tag_configure('user', foreground='blue', font=('Arial', 10, 'bold'))
        self.messages_text.tag_configure('timestamp', foreground='gray', font=('Arial', 8))
        
        # Input area
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill=tk.X, pady=5)
        
        self.message_entry = ttk.Entry(input_frame)
        self.message_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        self.message_entry.bind('<Return>', lambda e: self.send_message())
        
        ttk.Button(
            input_frame,
            text="Send",
            command=self.send_message
        ).pack(side=tk.LEFT, padx=2)
        
        # Emoji panel
        emoji_frame = ttk.Frame(chat_frame)
        emoji_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(emoji_frame, text="Emojis:").pack(side=tk.LEFT, padx=5)
        for emoji in self.emojis:
            ttk.Button(
                emoji_frame,
                text=emoji,
                width=3,
                command=lambda e=emoji: self.send_emoji(e)
            ).pack(side=tk.LEFT, padx=2)
        
        # Media and file panel
        media_frame = ttk.Frame(chat_frame)
        media_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(
            media_frame,
            text="📁 Send File",
            command=self.send_file
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            media_frame,
            text="🖼️ Send Image",
            command=self.send_image
        ).pack(side=tk.LEFT, padx=2)
        
        # Members panel (right)
        members_frame = ttk.LabelFrame(main_frame, text="Members", padding="10")
        members_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=5, pady=5)
        
        scrollbar_members = ttk.Scrollbar(members_frame)
        scrollbar_members.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.members_listbox = tk.Listbox(
            members_frame,
            width=20,
            height=20,
            yscrollcommand=scrollbar_members.set
        )
        self.members_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_members.config(command=self.members_listbox.yview)
        
        # Status bar
        status_frame = ttk.Frame(self.root)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)
        
        self.status_label = ttk.Label(
            status_frame,
            text=f"Logged in as: {self.username}",
            relief=tk.SUNKEN
        )
        self.status_label.pack(fill=tk.X)
        
        # Load rooms
        self.send_request({'action': 'get_rooms'})
    
    def create_room_dialog(self):
        """Create dialog to create new room."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Create New Room")
        dialog.geometry("300x150")
        
        ttk.Label(dialog, text="Room Name:").grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        room_name_entry = ttk.Entry(dialog, width=30)
        room_name_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Description:").grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        description_entry = ttk.Entry(dialog, width=30)
        description_entry.grid(row=1, column=1, padx=10, pady=10)
        
        def create_room():
            name = room_name_entry.get()
            description = description_entry.get()
            
            if not name:
                messagebox.showwarning("Input Error", "Please enter room name")
                return
            
            self.send_request({
                'action': 'create_room',
                'room_name': name,
                'description': description
            })
            dialog.destroy()
        
        ttk.Button(dialog, text="Create", command=create_room).grid(row=2, column=0, columnspan=2, pady=20)
    
    def on_room_selected(self, event):
        """Handle room selection."""
        selection = self.rooms_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        room_text = self.rooms_listbox.get(index)
        
        # Extract room ID from display text
        # Format is typically "Room Name (ID: X)"
        try:
            # Store room data during update
            if hasattr(self, 'rooms_data') and index < len(self.rooms_data):
                room_id = self.rooms_data[index]['id']
                self.send_request({
                    'action': 'join_room',
                    'room_id': room_id
                })
        except Exception as e:
            messagebox.showerror("Error", f"Error selecting room: {e}")
    
    def update_rooms_list(self, rooms):
        """Update rooms listbox."""
        self.rooms_listbox.delete(0, tk.END)
        self.rooms_data = rooms
        
        for room in rooms:
            display_text = f"{room['name']} (by {room['creator']})"
            self.rooms_listbox.insert(tk.END, display_text)
    
    def update_members_list(self, members):
        """Update members listbox."""
        self.members_listbox.delete(0, tk.END)
        for member in members:
            self.members_listbox.insert(tk.END, member)
    
    def display_messages(self, messages):
        """Display message history."""
        self.messages_text.config(state=tk.NORMAL)
        self.messages_text.delete(1.0, tk.END)
        
        for msg in messages:
            self.display_message(msg)
        
        self.messages_text.config(state=tk.DISABLED)
        self.messages_text.see(tk.END)
        
        # Get room members
        if self.current_room_id:
            self.send_request({
                'action': 'get_room_members',
                'room_id': self.current_room_id
            })
    
    def display_message(self, message):
        """Display a single message."""
        if isinstance(message, dict):
            sender = message.get('sender', 'Unknown')
            content = message.get('content', '')
            msg_type = message.get('type', 'text')
            timestamp = message.get('timestamp', '')
        else:
            return
        
        self.messages_text.config(state=tk.NORMAL)
        
        # Format timestamp
        if timestamp:
            try:
                dt = datetime.fromisoformat(timestamp)
                time_str = dt.strftime("%H:%M")
            except:
                time_str = ""
        else:
            time_str = datetime.now().strftime("%H:%M")
        
        # Display message
        self.messages_text.insert(tk.END, f"[{time_str}] ", 'timestamp')
        self.messages_text.insert(tk.END, f"{sender}: ", 'user')
        self.messages_text.insert(tk.END, f"{content}\n")
        
        self.messages_text.config(state=tk.DISABLED)
        self.messages_text.see(tk.END)
    
    def add_system_message(self, message):
        """Add system message."""
        self.messages_text.config(state=tk.NORMAL)
        self.messages_text.insert(tk.END, f"{message}\n", 'system')
        self.messages_text.config(state=tk.DISABLED)
        self.messages_text.see(tk.END)
    
    def send_message(self):
        """Send text message."""
        if not self.current_room_id:
            messagebox.showwarning("Warning", "Please select a room first")
            return
        
        content = self.message_entry.get()
        if not content:
            return
        
        self.send_request({
            'action': 'send_message',
            'room_id': self.current_room_id,
            'content': content,
            'type': 'text'
        })
        
        self.message_entry.delete(0, tk.END)
    
    def send_emoji(self, emoji):
        """Send emoji."""
        if not self.current_room_id:
            messagebox.showwarning("Warning", "Please select a room first")
            return
        
        self.send_request({
            'action': 'send_emoji',
            'room_id': self.current_room_id,
            'emoji': emoji
        })
    
    def send_file(self):
        """Send file."""
        if not self.current_room_id:
            messagebox.showwarning("Warning", "Please select a room first")
            return
        
        file_path = filedialog.askopenfilename(title="Select file to send")
        if not file_path:
            return
        
        try:
            file_path = Path(file_path)
            with open(file_path, 'rb') as f:
                file_data = base64.b64encode(f.read()).decode('utf-8')
            
            self.send_request({
                'action': 'upload_media',
                'room_id': self.current_room_id,
                'filename': file_path.name,
                'data': file_data
            })
            
            messagebox.showinfo("Success", "File sent!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send file: {e}")
    
    def send_image(self):
        """Send image."""
        if not self.current_room_id:
            messagebox.showwarning("Warning", "Please select a room first")
            return
        
        file_path = filedialog.askopenfilename(
            title="Select image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )
        if not file_path:
            return
        
        try:
            file_path = Path(file_path)
            with open(file_path, 'rb') as f:
                image_data = base64.b64encode(f.read()).decode('utf-8')
            
            self.send_request({
                'action': 'upload_media',
                'room_id': self.current_room_id,
                'filename': file_path.name,
                'data': image_data
            })
            
            messagebox.showinfo("Success", "Image sent!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send image: {e}")
    
    def clear_window(self):
        """Clear all widgets from window."""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def on_closing(self):
        """Handle window closing."""
        self.connected = False
        if self.socket:
            self.socket.close()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = AdvancedChatClient(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
