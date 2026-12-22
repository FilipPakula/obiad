
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from queue import Queue
from threading import Thread
from datetime import datetime
import winsound
import tkinter as tk

from GUI import CallApp


# ---------- CONFIGURATION ----------

PORT = 8765

BASE_DIR = Path(__file__).parent
SOUNDS_DIR = BASE_DIR / "sounds"

notifications = Queue()

CALLS = {
    "/call/lunch": {
        "name": "Obiad",
        "icon": "🍽️",
        "sound": "lunch.wav"
    },

    "/call/come": {
        "name": "Chodź na chwilę",
        "icon": "🔔",
        "sound": "come.wav"
    },

    "/call/urgent": {
        "name": "Pilne wezwanie",
        "icon": "🚨",
        "sound": "urgent.wav"
    }
}


# ---------- HTTP SERVER ----------

class CallHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        call = CALLS.get(self.path)

        if not call:
            self.send_response(404)
            self.end_headers()
            return

        # Add notification to queue
        notifications.put({
            "name": call["name"],
            "icon": call["icon"],
            "time": datetime.now().strftime("%H:%M:%S"),
            "completed": False
        })

        # Play sound
        sound_path = SOUNDS_DIR / call["sound"]

        if sound_path.exists():
            winsound.PlaySound(
                str(sound_path),
                winsound.SND_FILENAME | winsound.SND_ASYNC
            )

        self.send_response(200)
        self.end_headers()

        print(f"[CALL] {call['name']}")

    def log_message(self, format, *args):
        print(f"[HTTP] {self.path}")


def start_server():

    server = ThreadingHTTPServer(
        ("0.0.0.0", PORT),
        CallHandler
    )

    print(f"LAN Call System online: port {PORT}")

    server.serve_forever()


# ---------- APPLICATION ----------

if __name__ == "__main__":

    # Start HTTP server in background
    server_thread = Thread(
        target=start_server,
        daemon=True
    )

    server_thread.start()

    # Create hidden GUI
    root = tk.Tk()
    root.withdraw()

    app = CallApp(root, notifications)

    # Start application
    root.mainloop()
