import os
import shutil
import sys
import argparse
from datetime import datetime

class BackupManager:
    def __init__(self, source_dir, dest_dir):
        """
        Initialize Backup Manager with source and destination directories
        
        Args:
            source_dir (str): Path to source directory
            dest_dir (str): Path to destination directory
        """
        self.source_dir = source_dir
        self.dest_dir = dest_dir
        self.backup_count = 0
        self.skip_count = 0
        self.error_count = 0
        
    def validate_directories(self):
        """
        Validate that source and destination directories exist
        
        Returns:
            bool: True if directories are valid, False otherwise
        """
        try:
            # Check if source directory exists
            if not os.path.exists(self.source_dir):
                raise FileNotFoundError(f"Source directory does not exist: {self.source_dir}")
            
            # Check if source is actually a directory
            if not os.path.isdir(self.source_dir):
                raise NotADirectoryError(f"Source path is not a directory: {self.source_dir}")
            
            # Create destination directory if it doesn't exist
            if not os.path.exists(self.dest_dir):
                print(f"Destination directory does not exist. Creating: {self.dest_dir}")
                os.makedirs(self.dest_dir, exist_ok=True)
            
            # Check if destination is actually a directory
            if not os.path.isdir(self.dest_dir):
                raise NotADirectoryError(f"Destination path is not a directory: {self.dest_dir}")
                
            return True
            
        except Exception as e:
            print(f"❌ Error validating directories: {e}")
            return False
    
    def get_unique_filename(self, filename, dest_path):
        """
        Generate a unique filename by appending timestamp if file exists
        
        Args:
            filename (str): Original filename
            dest_path (str): Destination directory path
            
        Returns:
            str: Unique filename
        """
        name, ext = os.path.splitext(filename)
        new_filename = filename
        counter = 1
        
        # Check if file already exists in destination
        while os.path.exists(os.path.join(dest_path, new_filename)):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            if counter == 1:
                new_filename = f"{name}_{timestamp}{ext}"
            else:
                new_filename = f"{name}_{timestamp}_{counter}{ext}"
            counter += 1
            
        return new_filename
    
    def copy_file(self, source_file, dest_file):
        """
        Copy a single file with error handling
        
        Args:
            source_file (str): Source file path
            dest_file (str): Destination file path
            
        Returns:
            bool: True if copy successful, False otherwise
        """
        try:
            shutil.copy2(source_file, dest_file)
            return True
        except PermissionError as e:
            print(f"❌ Permission denied: {source_file} -> {e}")
            return False
        except Exception as e:
            print(f"❌ Error copying {source_file}: {e}")
            return False
    
    def perform_backup(self):
        """
        Perform the backup operation
        
        Returns:
            bool: True if backup completed successfully, False otherwise
        """
        print("=" * 60)
        print("📁 FILE BACKUP SYSTEM")
        print("=" * 60)
        print(f"Source:      {self.source_dir}")
        print(f"Destination: {self.dest_dir}")
        print("=" * 60)
        
        # Validate directories
        if not self.validate_directories():
            return False
        
        try:
            # Get list of files in source directory
            files = [f for f in os.listdir(self.source_dir) 
                    if os.path.isfile(os.path.join(self.source_dir, f))]
            
            if not files:
                print("ℹ️  No files found in source directory.")
                return True
            
            print(f"Found {len(files)} file(s) to backup...\n")
            
            # Process each file
            for filename in files:
                source_file_path = os.path.join(self.source_dir, filename)
                
                # Generate unique filename if needed
                unique_filename = self.get_unique_filename(filename, self.dest_dir)
                dest_file_path = os.path.join(self.dest_dir, unique_filename)
                
                # Copy file
                if self.copy_file(source_file_path, dest_file_path):
                    if filename == unique_filename:
                        print(f"✅ COPIED: {filename}")
                    else:
                        print(f"✅ COPIED: {filename} -> {unique_filename} (renamed)")
                    self.backup_count += 1
                else:
                    self.error_count += 1
            
            # Display summary
            self.display_summary()
            return True
            
        except Exception as e:
            print(f"❌ Fatal error during backup: {e}")
            return False
    
    def display_summary(self):
        """Display backup operation summary"""
        print("\n" + "=" * 60)
        print("📊 BACKUP SUMMARY")
        print("=" * 60)
        print(f"Files successfully backed up: {self.backup_count}")
        print(f"Files skipped/errors: {self.error_count}")
        print(f"Total files processed: {self.backup_count + self.error_count}")
        
        if self.backup_count > 0:
            print(f"\n✅ Backup completed successfully!")
            print(f"📍 Files saved to: {self.dest_dir}")
        else:
            print(f"\n⚠️  No files were backed up.")
        print("=" * 60)

def main():
    """
    Main function to handle command line arguments and execute backup
    """
    parser = argparse.ArgumentParser(
        description="File Backup System - Backup files from source to destination directory",
        epilog="Example: python backup.py /path/to/source /path/to/destination"
    )
    
    parser.add_argument(
        'source_dir',
        help='Path to the source directory containing files to backup'
    )
    
    parser.add_argument(
        'dest_dir', 
        help='Path to the destination directory for backup files'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Create backup manager and perform backup
    backup_manager = BackupManager(args.source_dir, args.dest_dir)
    success = backup_manager.perform_backup()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()