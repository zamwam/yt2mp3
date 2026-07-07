import os
import sys
import json
import shutil
import threading
import subprocess
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from datetime import datetime

import pystray
from PIL import Image, ImageDraw

# -----------------------------
# Paths
# -----------------------------

APP_DIR = Path.home() / ".yt_mp3_tray"

DOWNLOAD_DIR = Path.home() / "Downloads"

HISTORY_FILE = APP_DIR / "history.json"

APP_DIR.mkdir(exist_ok=True)


# -----------------------------
# Dependency Check
# -----------------------------

def check_dependencies():

    ffmpeg = shutil.which("ffmpeg")

    if not ffmpeg:
        tray_notify(
            "FFmpeg Missing",
            "Install FFmpeg and add it to PATH"
        )

    try:
        import yt_dlp

    except ImportError:

        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "-U",
                "yt-dlp"
            ],
            stdout=subprocess.DEVNULL
        )


# -----------------------------
# History
# -----------------------------

def save_history(url):

    history = []

    if HISTORY_FILE.exists():

        try:

            history = json.loads(
                HISTORY_FILE.read_text()
            )

        except:

            history = []


    history.append(
        {
            "url": url,
            "date":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }
    )


    HISTORY_FILE.write_text(
        json.dumps(
            history,
            indent=4
        )
    )



def open_history():

    if HISTORY_FILE.exists():

        os.startfile(
            HISTORY_FILE
        )

    else:

        messagebox.showinfo(
            "History",
            "No downloads yet"
        )



# -----------------------------
# Tray Notifications
# -----------------------------

def tray_notify(title, message):

    try:

        icon.notify(
            message,
            title
        )

    except:

        pass



# -----------------------------
# Downloader
# -----------------------------

def download_mp3(url):

    try:

        import yt_dlp


        DOWNLOAD_DIR.mkdir(
            exist_ok=True
        )


        options = {

            "format":
            "bestaudio/best",

            "outtmpl":
            str(
                DOWNLOAD_DIR /
                "%(title)s.%(ext)s"
            ),

            "noplaylist":
            True,

            "writethumbnail":
            True,

            "postprocessors":
            [

                {

                    "key":
                    "FFmpegExtractAudio",

                    "preferredcodec":
                    "mp3",

                    "preferredquality":
                    "320"

                },

                {

                    "key":
                    "FFmpegMetadata"

                },

                {

                    "key":
                    "EmbedThumbnail"

                }

            ]

        }


        tray_notify(
            "Downloading",
            url
        )


        with yt_dlp.YoutubeDL(options) as ydl:

            ydl.download(
                [url]
            )


        save_history(url)


        tray_notify(
            "Complete",
            "MP3 saved to Downloads"
        )


    except Exception as e:


        tray_notify(
            "Download Error",
            str(e)
        )



# -----------------------------
# URL Window
# -----------------------------

def open_download_window():


    root = tk.Tk()

    root.title(
        "YT MP3 Downloader"
    )

    root.geometry(
        "520x180"
    )

    root.resizable(
        False,
        False
    )


    tk.Label(
        root,
        text="YouTube URL",
        font=("Arial", 12)
    ).pack(
        pady=8
    )


    url_box = tk.Entry(
        root,
        width=65
    )

    url_box.pack()



    # Auto paste clipboard

    try:

        clip = root.clipboard_get()

        if (
            "youtube.com" in clip
            or
            "youtu.be" in clip
        ):

            url_box.insert(
                0,
                clip
            )

    except:

        pass



    def paste():

        try:

            data = root.clipboard_get()

            url_box.delete(
                0,
                tk.END
            )

            url_box.insert(
                0,
                data
            )

        except:

            pass



    def copy():

        root.clipboard_clear()

        root.clipboard_append(
            url_box.get()
        )



    def clear():

        url_box.delete(
            0,
            tk.END
        )



    def download():

        url = url_box.get().strip()

        if not url:

            return


        threading.Thread(
            target=download_mp3,
            args=(url,),
            daemon=True
        ).start()


        root.destroy()



    buttons = tk.Frame(
        root
    )

    buttons.pack(
        pady=15
    )


    tk.Button(
        buttons,
        text="📋 Paste",
        width=12,
        command=paste
    ).grid(
        row=0,
        column=0,
        padx=5
    )


    tk.Button(
        buttons,
        text="📄 Copy",
        width=12,
        command=copy
    ).grid(
        row=0,
        column=1,
        padx=5
    )


    tk.Button(
        buttons,
        text="🗑 Clear",
        width=12,
        command=clear
    ).grid(
        row=0,
        column=2,
        padx=5
    )


    tk.Button(
        root,
        text="⬇ Download MP3",
        width=25,
        command=download
    ).pack()



    url_box.focus()

    root.mainloop()



# -----------------------------
# Tray Icon
# -----------------------------

def create_icon():

    img = Image.new(
        "RGB",
        (64,64),
        "black"
    )

    draw = ImageDraw.Draw(img)


    draw.ellipse(
        (10,10,54,54),
        fill="red"
    )


    draw.text(
        (20,25),
        "YT",
        fill="white"
    )


    return img



def open_downloads():

    os.startfile(
        DOWNLOAD_DIR
    )



def quit_app(icon,item):

    icon.stop()



menu = pystray.Menu(

    pystray.MenuItem(
        "🎵 Download MP3",
        lambda icon,item:
        open_download_window()
    ),


    pystray.MenuItem(
        "📂 Open Downloads",
        lambda icon,item:
        open_downloads()
    ),


    pystray.MenuItem(
        "📜 History",
        lambda icon,item:
        open_history()
    ),


    pystray.MenuItem(
        "❌ Exit",
        quit_app
    )

)



icon = pystray.Icon(

    "YT MP3 Downloader",

    create_icon(),

    "YT MP3 Downloader",

    menu

)



# -----------------------------
# Start
# -----------------------------

if __name__ == "__main__":

    check_dependencies()

    icon.run()