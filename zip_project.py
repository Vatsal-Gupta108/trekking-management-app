import os
import zipfile

def zip_project():
    zip_name = "submission.zip"
    
    # Folders to exclude from the zip file
    exclude_dirs = {
        "node_modules", 
        "__pycache__", 
        ".git", 
        ".vscode", 
        "dist", 
        ".idea",
        "venv",
        ".venv",
        "env",
        ".env"
    }
    
    # Files to exclude from the zip file
    exclude_files = {
        "submission.zip", 
        "celerybeat-schedule.db", 
        "celerybeat-schedule.dat",
        "celerybeat-schedule.dir",
        "celerybeat-schedule.bak",
        "dump.rdb"
    }

    print("==========================================")
    print(f"Starting packaging for {zip_name}...")
    print("==========================================")
    
    count = 0
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk("."):
            # Prune directories in-place so os.walk does not search them
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            # Skip any paths that belong to python virtual environments
            path_parts = set(os.path.normpath(root).split(os.sep))
            if path_parts.intersection({"venv", ".venv", "env", "node_modules", "__pycache__"}):
                continue
                
            for file in files:
                if file in exclude_files:
                    continue
                # Skip compiled python files
                if file.endswith((".pyc", ".pyo", ".pyd")):
                    continue
                    
                file_path = os.path.join(root, file)
                archive_name = os.path.relpath(file_path, ".")
                
                zipf.write(file_path, archive_name)
                print(f"Compressed: {archive_name}")
                count += 1
                
    print("==========================================")
    print(f"Successfully added {count} files!")
    if os.path.exists(zip_name):
        size_mb = os.path.getsize(zip_name) / (1024 * 1024)
        print(f"Archive Created: {os.path.abspath(zip_name)}")
        print(f"Final Zip File Size: {size_mb:.2f} MB")
    print("==========================================")

if __name__ == "__main__":
    zip_project()
