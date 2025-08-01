# YouTube Video Downloader (Tkinter + Pytube)

A simple Python GUI application to download YouTube videos using [pytube](https://github.com/pytube/pytube) and [tkinter](https://docs.python.org/3/library/tkinter.html).

## Features

- Download any YouTube video by URL
- Choose the download folder using a dialog
- Simple, user-friendly interface

## Requirements

- Python 3.x
- pytube
- tkinter (comes with standard Python installations)

## Installation

1. **Clone or download this repository**

2. **Install dependencies**

   Open Command Prompt and run:
   ```
   pip install pytube
   ```

3. **Run the application**

   ```
   python tt.py
   ```

## Usage

1. Enter the YouTube video URL in the input box.
2. Click **Download Video**.
3. Choose a folder to save the video.
4. Wait for the download to complete. You will see a success message when done.

## Troubleshooting

- If you get errors about pytube, try updating it:
  ```
  pip install --upgrade pytube
  ```
- If you have issues with certain videos, it may be due to YouTube changes. Check the [pytube GitHub issues](https://github.com/pytube/pytube/issues) for updates.

## License

This project is for educational purposes.