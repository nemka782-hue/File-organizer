# File Organizer

A simple Python script that sorts files in a given folder into subfolders based on their file extension.

## Features
- Automatically sorts files into `Images`, `Documents`, `Archives`, and `Other`
- Creates target subfolders if they do not exist
- Skips existing folders and checks if the given path is valid
- Prints a summary of moved files

## How to run
```bash
python organizer.py
```
Only uses built-in Python modules (`os`, `shutil`).

## Ideas for later
- [ ] Add a dry-run mode to preview changes without moving files
- [ ] Support custom categories via a config file