import subprocess
import sys
import shutil
import os

scripts_to_run = [
    "AniList DB/scraper.py",
    "embbed/masher.py",
    "embbed/interactive_map.py"
]

DEFAULT_OUTPUT = "anime_embeddings.json"
BACKUP_DIR = "AniList DB/backups"

print("=============================================")
print("        LAUNCHING MASTER PIPELINE            ")
print("=============================================\n")

backup_input = input("Enter a backup name for this run:").strip()

if not backup_input:
    print("Error: Backup name cannot be empty. Pipline aborted.")
    sys.exit(1)

os.makedirs(BACKUP_DIR, exist_ok=True)
backup_filename = os.path.join(BACKUP_DIR, f"anime_embeddings_{backup_input}.json")

for script in scripts_to_run:
    print(f"Executing: {script}")

    try:
        subprocess.run([sys.executable, script], check=True)
        print(f"{script} finished successfully.")
    
    except subprocess.CalledProcessError:
        print(f"Error: {script} crashed or was interrupted.")
        print("Halting Pipline")
        sys.exit(1)

print("\n=============================================")
print("          CREATING DATA BACKUP               ")
print("=============================================")

if os.path.exists(DEFAULT_OUTPUT):
    try:
        shutil.copyfile(DEFAULT_OUTPUT, backup_filename)
        print(f"✓ Success! Current run backed up to:")
        print(f"{backup_filename}")
    except Exception as e:
        print(f"Could not create backup file: {e}")
else:
    print(f"Warning: Could not find '{DEFAULT_OUTPUT}' to backup.")

print("=============================================")
print("          ALL PROCESSES COMPLETE             ")
print("=============================================")