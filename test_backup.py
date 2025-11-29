import os
import tempfile
import shutil
from backup import BackupManager

def create_test_files(directory, num_files=5):
    """Create test files in the specified directory"""
    for i in range(num_files):
        file_path = os.path.join(directory, f"test_file_{i+1}.txt")
        with open(file_path, 'w') as f:
            f.write(f"This is test file {i+1}\n")
            f.write("Backup system test content.\n")

def test_backup_system():
    """Test the backup system with various scenarios"""
    print("🧪 TESTING BACKUP SYSTEM")
    print("=" * 50)
    
    # Create temporary directories for testing
    with tempfile.TemporaryDirectory() as temp_dir:
        source_dir = os.path.join(temp_dir, "source")
        dest_dir = os.path.join(temp_dir, "destination")
        
        # Create directories
        os.makedirs(source_dir)
        os.makedirs(dest_dir)
        
        # Create test files
        create_test_files(source_dir, 3)
        print("✅ Created test files in source directory")
        
        # Test 1: Normal backup
        print("\n1. Testing normal backup...")
        backup_manager = BackupManager(source_dir, dest_dir)
        backup_manager.perform_backup()
        
        # Test 2: Backup with duplicate files (should rename)
        print("\n2. Testing backup with duplicate files...")
        create_test_files(source_dir, 2)  # Add 2 more files
        backup_manager = BackupManager(source_dir, dest_dir)
        backup_manager.perform_backup()
        
        # Test 3: Invalid source directory
        print("\n3. Testing invalid source directory...")
        backup_manager = BackupManager("/invalid/path", dest_dir)
        backup_manager.perform_backup()
        
        print("\n" + "=" * 50)
        print("🎯 ALL TESTS COMPLETED")

if __name__ == "__main__":
    test_backup_system()