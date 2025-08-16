import argparse
from pathlib import Path
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename='organizer.log',
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# File type mapping
CATEGORIES = {
    ".py": "Python_Code",
    ".txt": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".pdf": "Documents"
}


def organize_directory(source: Path, dry_run: bool = False):
    if not source.exists() or not source.is_dir():
        logging.error(f"Invalid source directory: {source}")
        print(f"❌ Invalid source directory: {source}")
        return

    files_moved = 0
    errors = 0

    for item in source.glob("*"):
        if item.is_file():
            ext = item.suffix.lower()
            category = CATEGORIES.get(ext, "Other")
            target_dir = source / category

            try:
                if not target_dir.exists():
                    logging.info(f"Creating directory: {target_dir}")
                    if not dry_run:
                        target_dir.mkdir()

                # Handle duplicate file names
                target_path = target_dir / item.name
                count = 1
                while target_path.exists():
                    new_name = f"{item.stem}({count}){item.suffix}"
                    target_path = target_dir / new_name
                    count += 1

                logging.info(f"Moving {item} → {target_path}")
                if dry_run:
                    print(f"[DRY-RUN] Would move {item} → {target_path}")
                else:
                    shutil.move(str(item), str(target_path))
                    print(f"✅ Moved {item.name} → {category}")
                files_moved += 1

            except PermissionError:
                logging.error(f"Permission denied: {item}")
                print(f"⚠️ Permission denied: {item}")
                errors += 1
            except Exception as e:
                logging.error(f"Error moving {item}: {e}")
                print(f"⚠️ Error moving {item}: {e}")
                errors += 1

    # Summary
    print("\n📊 Summary Report")
    print(f"Files moved: {files_moved}")
    print(f"Errors: {errors}")
    logging.info(f"Summary - Files moved: {files_moved}, Errors: {errors}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Automated File Organizer")
    parser.add_argument("source", help="Directory to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    args = parser.parse_args()

    organize_directory(Path(args.source), args.dry_run)
