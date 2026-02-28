import os
import shutil
import sys
from mutagen.easyid3 import EasyID3
from mutagen.mp4 import MP4

def get_tags(path):
    """Extracts Artist, Album, and Title from MP3 or M4A metadata."""
    try:
        if path.endswith('.mp3'):
            tag = EasyID3(path)
            return (tag.get('artist', ['Unknown'])[0], 
                    tag.get('album', ['Unknown'])[0], 
                    tag.get('title', ['Unknown'])[0])
        elif path.endswith('.m4a'):
            tag = MP4(path)
            return (tag.get('\xa9ART', ['Unknown'])[0], 
                    tag.get('\xa9alb', ['Unknown'])[0], 
                    tag.get('\xa9nam', ['Unknown'])[0])
    except Exception:
        return None

def clean_path(path):
    """Cleans up paths, especially if dragged and dropped into terminal."""
    return path.strip().replace("\\", "").rstrip("/")

def main():
    print("--- 📱 iPod Music Organizer ---")
    
    # 1. Ask for Source (Where the iPod is mounted)
    default_src = os.path.expanduser("~/Desktop/iPod_Mount")
    src_input = input(f"Enter the path to your mounted iPod (Default: {default_src}): ")
    source = clean_path(src_input) if src_input else default_src
    
    # 2. Ask for Destination (Where to save organized music)
    default_dest = os.path.expanduser("~/Desktop/Exported_iPod_Music")
    dest_input = input(f"Enter the export destination (Default: {default_dest}): ")
    destination = clean_path(dest_input) if dest_input else default_dest

    # Verify the iPod path exists
    music_root = os.path.join(source, "iTunes_Control/Music")
    if not os.path.exists(music_root):
        print(f"❌ Error: Cannot find iPod music at {music_root}")
        print("Tip: Make sure you ran 'ifuse' before running this script.")
        return

    print(f"\n🚀 Starting extraction...")
    print(f"📁 From: {source}")
    print(f"📂 To: {destination}\n")

    if not os.path.exists(destination):
        os.makedirs(destination)

    count = 0
    for root, _, files in os.walk(music_root):
        for f in files:
            if f.startswith('.') or not (f.endswith('.mp3') or f.endswith('.m4a')):
                continue
            
            old_path = os.path.join(root, f)
            metadata = get_tags(old_path)
            
            if metadata:
                # Clean metadata for folder safety
                artist, album, title = [str(m).replace("/", "-").strip() for m in metadata]
                
                save_dir = os.path.join(destination, artist, album)
                os.makedirs(save_dir, exist_ok=True)
                
                ext = os.path.splitext(f)[1]
                new_path = os.path.join(save_dir, f"{title}{ext}")
                
                shutil.copy2(old_path, new_path)
                count += 1
                if count % 50 == 0:
                    print(f"Progress: {count} songs organized...")

    print(f"\n✅ Done! {count} tracks successfully organized.")

if __name__ == "__main__":
    main()