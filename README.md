# iPod-Mover 📱🎵

A Python utility to rescue and organize music from legacy iPod Touch (iOS) devices.

## The Problem
Apple obscures the file structure on iPod Touch devices. While the music is there, the filenames are converted to cryptic 4-letter strings (e.g., `ASDF.mp3`) and hidden in randomized folders. 

**iPod-Mover** mounts the iPod's filesystem, reads the internal ID3 metadata (Artist, Album, Title), and reconstructs a clean, organized library on your computer.

---

## 🛠 Prerequisites

### 1. Hardware Communication
You need tools to mount the iOS filesystem as a readable drive on macOS:
* **macFUSE**: [Download & Install](https://macfuse.io/)
  * *Note: You must allow the system extension in System Settings > Privacy & Security.*
* **ifuse**: Install via Homebrew:
  ```bash
  brew tap gromgit/fuse
  brew install ifuse-mac