# YouTube Video Downloader

A simple command-line tool to download YouTube videos directly from your terminal.

## What It Is

A lightweight Python script that downloads YouTube videos to your Downloads folder. It automatically installs dependencies and downloads videos at 1440p quality (or best available).

## How It Works

Simply type `download` followed by a YouTube URL:

```bash
download https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

The video will be saved to your Downloads folder with its original title.

**Optional:** Specify a custom output path:
```bash
download https://www.youtube.com/watch?v=dQw4w9WgXcQ "C:\Videos\my-video.mp4"
```

## Setup

### Windows

1. Download both `download.bat` and `download.py` to your user folder (`C:\Users\YourUsername\`)

2. Add your user folder to PATH:
   - Press `Win + R`, type `sysdm.cpl`, and press Enter
   - Go to **Advanced** → **Environment Variables**
   - Under **User variables**, select **Path** → **Edit**
   - Add: `C:\Users\YourUsername` (replace with your actual username)
   - Click **OK** on all dialogs

3. Open a new Command Prompt and type:
   ```cmd
   download https://www.youtube.com/watch?v=dQw4w9WgXcQ
   ```

### Mac/Linux

1. Download `download.py` to your home folder

2. Make it executable and create an alias:
   ```bash
   chmod +x ~/download.py
   echo 'alias download="python3 ~/download.py"' >> ~/.bashrc  # or ~/.zshrc for Mac
   source ~/.bashrc  # or source ~/.zshrc for Mac
   ```

3. Use the command:
   ```bash
   download https://www.youtube.com/watch?v=dQw4w9WgXcQ
   ```

## Requirements

- Python 3.6+
- `yt-dlp` (automatically installed on first run)

## License

MIT
