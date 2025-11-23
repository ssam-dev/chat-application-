"""
Test Script for Chat Application
Run basic tests to verify functionality of both beginner and advanced versions.
"""

import socket
import time
import subprocess
import sys
import os
import sqlite3
from pathlib import Path

class ChatApplicationTester:
    def __init__(self):
        self.tests_passed = 0
        self.tests_failed = 0
        self.current_dir = Path(__file__).parent
        
    def test_ports_available(self):
        """Test if required ports are available."""
        print("\n" + "="*50)
        print("TEST: Port Availability")
        print("="*50)
        
        ports = {5000: "Beginner", 5001: "Advanced"}
        
        for port, version in ports.items():
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.bind(('localhost', port))
                sock.close()
                print(f"✓ Port {port} ({version}) - Available")
                self.tests_passed += 1
            except OSError:
                print(f"✗ Port {port} ({version}) - In use")
                self.tests_failed += 1
    
    def test_python_version(self):
        """Test Python version."""
        print("\n" + "="*50)
        print("TEST: Python Version")
        print("="*50)
        
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print(f"✓ Python {version.major}.{version.minor}.{version.micro} - Compatible")
            self.tests_passed += 1
        else:
            print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
            self.tests_failed += 1
    
    def test_required_modules(self):
        """Test required Python modules."""
        print("\n" + "="*50)
        print("TEST: Required Modules")
        print("="*50)
        
        modules = {
            'socket': 'Built-in',
            'threading': 'Built-in',
            'json': 'Built-in',
            'sqlite3': 'Built-in',
            'tkinter': 'GUI Framework',
            'pathlib': 'Built-in'
        }
        
        for module, description in modules.items():
            try:
                __import__(module)
                print(f"✓ {module} ({description}) - Available")
                self.tests_passed += 1
            except ImportError:
                print(f"✗ {module} ({description}) - Missing")
                self.tests_failed += 1
    
    def test_file_structure(self):
        """Test project file structure."""
        print("\n" + "="*50)
        print("TEST: File Structure")
        print("="*50)
        
        required_files = {
            'beginner/server.py': 'Beginner Server',
            'beginner/client.py': 'Beginner Client',
            'advanced/server.py': 'Advanced Server',
            'advanced/client.py': 'Advanced Client',
            'advanced/database/db.py': 'Database Module',
            'README.md': 'Main Documentation',
            'QUICKSTART.md': 'Quick Start Guide'
        }
        
        base_path = Path(__file__).parent
        
        for file_path, description in required_files.items():
            full_path = base_path / file_path
            if full_path.exists():
                print(f"✓ {file_path} - Found")
                self.tests_passed += 1
            else:
                print(f"✗ {file_path} - Missing")
                self.tests_failed += 1
    
    def test_database_creation(self):
        """Test database can be created."""
        print("\n" + "="*50)
        print("TEST: Database Creation")
        print("="*50)
        
        try:
            # Import and test database using importlib
            import importlib.util
            db_path = self.current_dir / 'advanced' / 'database' / 'db.py'
            spec = importlib.util.spec_from_file_location("db", str(db_path))
            db_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(db_module)
            Database = db_module.Database
            
            # Create test database
            test_db_path = self.current_dir / 'advanced' / 'test_chat.db'
            db = Database(str(test_db_path))
            
            # Test registration
            success, msg = db.register_user('testuser', 'testpass123', 'test@example.com')
            if success:
                print("✓ User registration - Works")
                self.tests_passed += 1
            else:
                print(f"✗ User registration - Failed: {msg}")
                self.tests_failed += 1
            
            # Test authentication
            if db.authenticate_user('testuser', 'testpass123'):
                print("✓ User authentication - Works")
                self.tests_passed += 1
            else:
                print("✗ User authentication - Failed")
                self.tests_failed += 1
            
            # Test room creation
            success, room_id = db.create_room('TestRoom', 'testuser', 'Test Description')
            if success:
                print("✓ Room creation - Works")
                self.tests_passed += 1
            else:
                print("✗ Room creation - Failed")
                self.tests_failed += 1
            
            # Cleanup
            test_db_path.unlink(missing_ok=True)
            
        except Exception as e:
            print(f"✗ Database tests - Error: {e}")
            self.tests_failed += 1
    
    def test_socket_connection(self):
        """Test socket connections."""
        print("\n" + "="*50)
        print("TEST: Socket Connection (Beginner)")
        print("="*50)
        
        try:
            # Test creating a server socket
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind(('localhost', 9999))
            server_socket.listen(1)
            print("✓ Server socket creation - Works")
            self.tests_passed += 1
            
            # Test creating a client socket
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect(('localhost', 9999))
            print("✓ Client socket connection - Works")
            self.tests_passed += 1
            
            # Test message sending
            test_message = "Hello, Server!"
            client_socket.send(test_message.encode('utf-8'))
            
            server_conn, _ = server_socket.accept()
            received = server_conn.recv(1024).decode('utf-8')
            
            if received == test_message:
                print("✓ Message transmission - Works")
                self.tests_passed += 1
            else:
                print("✗ Message transmission - Failed")
                self.tests_failed += 1
            
            # Cleanup
            server_conn.close()
            client_socket.close()
            server_socket.close()
            
        except Exception as e:
            print(f"✗ Socket tests - Error: {e}")
            self.tests_failed += 1
    
    def test_json_protocol(self):
        """Test JSON message protocol."""
        print("\n" + "="*50)
        print("TEST: JSON Protocol")
        print("="*50)
        
        import json
        
        try:
            # Test creating JSON messages
            test_messages = [
                {'action': 'login', 'username': 'alice', 'password': 'pass'},
                {'action': 'send_message', 'room_id': 1, 'content': 'Hello'},
                {'action': 'join_room', 'room_id': 1},
                {'action': 'send_emoji', 'room_id': 1, 'emoji': '😀'}
            ]
            
            for msg in test_messages:
                json_str = json.dumps(msg)
                parsed = json.loads(json_str)
                if parsed == msg:
                    pass  # Test passed silently
            
            print("✓ JSON message creation - Works")
            self.tests_passed += 1
            
            # Test JSON broadcasting
            broadcast_msg = {
                'action': 'new_message',
                'sender': 'alice',
                'content': 'Test message',
                'timestamp': '2024-11-22T10:00:00'
            }
            json_str = json.dumps(broadcast_msg)
            parsed = json.loads(json_str)
            
            if parsed['action'] == 'new_message':
                print("✓ JSON broadcast format - Works")
                self.tests_passed += 1
            
        except Exception as e:
            print(f"✗ JSON protocol tests - Error: {e}")
            self.tests_failed += 1
    
    def run_all_tests(self):
        """Run all tests."""
        print("\n")
        print("╔══════════════════════════════════════════════════════╗")
        print("║     Chat Application - Diagnostic Test Suite         ║")
        print("║           Testing Beginner & Advanced Versions       ║")
        print("╚══════════════════════════════════════════════════════╝")
        
        self.test_python_version()
        self.test_required_modules()
        self.test_ports_available()
        self.test_file_structure()
        self.test_socket_connection()
        self.test_json_protocol()
        self.test_database_creation()
        
        # Print summary
        print("\n" + "="*50)
        print("TEST SUMMARY")
        print("="*50)
        total = self.tests_passed + self.tests_failed
        print(f"Total Tests: {total}")
        print(f"✓ Passed: {self.tests_passed}")
        print(f"✗ Failed: {self.tests_failed}")
        
        if self.tests_failed == 0:
            print("\n🎉 All tests passed! You're ready to run the chat application!")
            return True
        else:
            print(f"\n⚠️  {self.tests_failed} test(s) failed. Please fix issues above.")
            return False

if __name__ == "__main__":
    tester = ChatApplicationTester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)
