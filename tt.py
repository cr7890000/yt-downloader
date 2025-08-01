import tkinter as tk
from tkinter import messagebox, filedialog
from pytube import YouTube
import traceback
import re

def download_video():
    url = url_entry.get().strip()
    print(f"URL entered: {url}")
    if not url:
        messagebox.showerror("Error", "Please enter a YouTube video URL")
        return

    # Simple URL validation (basic)
    yt_url_pattern = r'(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+'
    if not re.match(yt_url_pattern, url):
        messagebox.showerror("Error", "Please enter a valid YouTube video URL")
        return

    root.update()  # to make sure the dialog opens properly
    save_path = filedialog.askdirectory()
    print(f"Save path chosen: {save_path}")
    if not save_path:
        return  # User cancelled

    try:
        # Patch to reduce chance of 400 errors
        from pytube import request
        request.default_range_size = 1048576  # 1MB chunk size

        yt = YouTube(url)
        print(f"Downloading: {yt.title}")
        stream = yt.streams.get_highest_resolution()
        stream.download(save_path)
        messagebox.showinfo("Success", f"Video downloaded to:\n{save_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to download video:\n{e}")
        print(traceback.format_exc())

root = tk.Tk()
root.title("YouTube Video Downloader")
root.geometry("500x150")

tk.Label(root, text="Enter YouTube Video URL:").pack(pady=5)
url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

download_btn = tk.Button(root, text="Download Video", command=download_video)
download_btn.pack(pady=20)

root.mainloop()
