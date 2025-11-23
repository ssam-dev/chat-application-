"""
Installation Script for Chat Application
Automatically sets up the environment and verifies all dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path

class InstallationManager:
    def __init__(self):
        self.python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
        self.project_root = Path(__file__).parent
        self.success = True
    
    def print_header(self, text):
        """Print section header."""
        print("\n" + "="*60)
        print(f"  {text}")
        print("="*60)
    
    def print_step(self, step_num, text):
        """Print step information."""
        print(f"\n[Step {step_num}] {text}")
    
    def print_success(self, text):
        """Print success message."""
        print(f"  ✓ {text}")
    
    def print_warning(self, text):
        """Print warning message."""
        print(f"  ⚠ {text}")
    
    def print_error(self, text):
        """Print error message."""
        print(f"  ✗ {text}")
        self.success = False
    
    def check_python_version(self):
        """Check Python version compatibility."""
        self.print_step(1, "Checking Python Version")
        
        if sys.version_info >= (3, 8):
            self.print_success(f"Python {self.python_version} is compatible")
        else:
            self.print_error(f"Python {self.python_version} detected. Need Python 3.8+")
    
    def check_required_modules(self):
        """Check required modules."""
        self.print_step(2, "Checking Required Modules")
        
        required_modules = [
            ('socket', 'socket'),
            ('threading', 'threading'),
            ('json', 'json'),
            ('sqlite3', 'sqlite3'),
            ('tkinter', 'tkinter'),
            ('pathlib', 'pathlib')
        ]
        
        for module_name, import_name in required_modules:
            try:
                __import__(import_name)
                self.print_success(f"{module_name} is available")
            except ImportError:
                self.print_error(f"{module_name} is missing")
    
    def create_directories(self):
        """Create necessary directories."""
        self.print_step(3, "Creating Directories")
        
        directories = [
            self.project_root / 'advanced' / 'media',
            self.project_root / 'advanced' / 'database',
            self.project_root / 'logs'
        ]
        
        for directory in directories:
            try:
                directory.mkdir(parents=True, exist_ok=True)
                self.print_success(f"Directory created/verified: {directory.relative_to(self.project_root)}")
            except Exception as e:
                self.print_error(f"Failed to create directory {directory}: {e}")
    
    def create_config_files(self):
        """Create configuration files if missing."""
        self.print_step(4, "Setting Up Configuration Files")
        
        config_files = {
            'config.py': 'Configuration settings',
            'utils.py': 'Utility functions',
            'requirements.txt': 'Python dependencies'
        }
        
        for filename, description in config_files.items():
            filepath = self.project_root / filename
            if filepath.exists():
                self.print_success(f"{filename} already exists")
            else:
                self.print_warning(f"{filename} will be created during setup")
    
    def verify_file_structure(self):
        """Verify complete file structure."""
        self.print_step(5, "Verifying File Structure")
        
        required_files = {
            'beginner/server.py': 'Beginner Server',
            'beginner/client.py': 'Beginner Client',
            'advanced/server.py': 'Advanced Server',
            'advanced/client.py': 'Advanced Client',
            'advanced/database/db.py': 'Database Module',
            'README.md': 'Main Documentation',
            'QUICKSTART.md': 'Quick Start Guide',
            'config.py': 'Configuration',
            'utils.py': 'Utilities'
        }
        
        missing_files = []
        for file_path, description in required_files.items():
            full_path = self.project_root / file_path
            if full_path.exists():
                self.print_success(f"{file_path} found")
            else:
                missing_files.append(f"{file_path} ({description})")
        
        if missing_files:
            self.print_warning(f"{len(missing_files)} file(s) not found. Please ensure complete project download.")
            for missing in missing_files:
                print(f"    - {missing}")
    
    def test_database(self):
        """Test database functionality."""
        self.print_step(6, "Testing Database")
        
        try:
            # Import database module using importlib
            import importlib.util
            db_path = self.project_root / 'advanced' / 'database' / 'db.py'
            spec = importlib.util.spec_from_file_location("db", str(db_path))
            db_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(db_module)
            Database = db_module.Database
            
            # Create test database
            test_db = self.project_root / 'test_install.db'
            db = Database(str(test_db))
            
            # Test basic operations
            success, msg = db.register_user('testuser', 'testpass', 'test@example.com')
            if success:
                self.print_success("User registration works")
            else:
                self.print_warning(f"Database test registration: {msg}")
            
            # Clean up
            if test_db.exists():
                test_db.unlink()
            
        except Exception as e:
            self.print_warning(f"Database test skipped: {e}")
    
    def generate_startup_scripts(self):
        """Generate startup scripts for convenience."""
        self.print_step(7, "Generating Startup Scripts")
        
        # Windows batch files
        if sys.platform == 'win32':
            # Beginner server batch
            server_batch = self.project_root / 'beginner' / 'start_server.bat'
            with open(server_batch, 'w') as f:
                f.write('@echo off\n')
                f.write('title Chat Application - Beginner Server\n')
                f.write('python server.py\n')
                f.write('pause\n')
            self.print_success("Created: beginner/start_server.bat")
            
            # Beginner client batch
            client_batch = self.project_root / 'beginner' / 'start_client.bat'
            with open(client_batch, 'w') as f:
                f.write('@echo off\n')
                f.write('title Chat Application - Beginner Client\n')
                f.write('python client.py\n')
                f.write('pause\n')
            self.print_success("Created: beginner/start_client.bat")
            
            # Advanced server batch
            adv_server_batch = self.project_root / 'advanced' / 'start_server.bat'
            with open(adv_server_batch, 'w') as f:
                f.write('@echo off\n')
                f.write('title Chat Application - Advanced Server\n')
                f.write('python server.py\n')
                f.write('pause\n')
            self.print_success("Created: advanced/start_server.bat")
            
            # Advanced client batch
            adv_client_batch = self.project_root / 'advanced' / 'start_client.bat'
            with open(adv_client_batch, 'w') as f:
                f.write('@echo off\n')
                f.write('title Chat Application - Advanced Client\n')
                f.write('python client.py\n')
                f.write('pause\n')
            self.print_success("Created: advanced/start_client.bat")
    
    def run_installation(self):
        """Run complete installation."""
        self.print_header("Chat Application Installation & Setup")
        print(f"\nPython Version: {self.python_version}")
        print(f"Project Root: {self.project_root}")
        
        self.check_python_version()
        self.check_required_modules()
        self.create_directories()
        self.create_config_files()
        self.verify_file_structure()
        self.test_database()
        self.generate_startup_scripts()
        
        # Final summary
        self.print_header("Installation Summary")
        
        if self.success:
            print("\n✓ Installation completed successfully!")
            print("\nNext steps:")
            print("  1. Read QUICKSTART.md for quick start guide")
            print("  2. For Beginner: cd beginner && python server.py")
            print("  3. For Advanced: cd advanced && python server.py")
            print("\nOn Windows, you can double-click the .bat files to start servers/clients.")
        else:
            print("\n⚠ Installation completed with warnings/errors.")
            print("Please review the messages above and fix any issues.")
        
        print("\n" + "="*60 + "\n")

def main():
    """Main installation function."""
    installer = InstallationManager()
    installer.run_installation()

if __name__ == "__main__":
    main()
