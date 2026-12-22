
import tkinter as tk
from queue import Empty


class CallApp:

    def __init__(self, root, notifications):

        self.root = root
        self.notifications = notifications

        self.pending = []

        # Window configuration
        root.title("LAN Call System")
        root.geometry("420x500")
        root.minsize(350, 350)
        root.configure(bg="#17191f")

        # Build interface
        self.create_header()
        self.create_list()
        self.create_footer()

        # Check for notifications
        self.root.after(150, self.check_notifications)

    # ---------- HEADER ----------

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#222630",
            pady=15
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="LAN CALL SYSTEM",
            font=("Segoe UI", 17, "bold"),
            fg="white",
            bg="#222630"
        ).pack()

        tk.Label(
            header,
            text="● SYSTEM ONLINE",
            font=("Segoe UI", 9),
            fg="#55d68b",
            bg="#222630"
        ).pack(pady=(5, 0))

    # ---------- NOTIFICATION LIST ----------

    def create_list(self):

        tk.Label(
            self.root,
            text="PRZYJĘTE POWIADOMIENIA",
            font=("Segoe UI", 10, "bold"),
            fg="#aab1c0",
            bg="#17191f"
        ).pack(anchor="w", padx=20, pady=(20, 10))

        self.list_frame = tk.Frame(
            self.root,
            bg="#17191f"
        )

        self.list_frame.pack(
            fill="both",
            expand=True,
            padx=15
        )

        self.refresh_list()

    def create_notification(self, notification):

        card = tk.Frame(
            self.list_frame,
            bg="#252a35",
            padx=12,
            pady=12
        )

        card.pack(fill="x", pady=5)

        completed = tk.BooleanVar(
            value=notification.get("completed", False)
        )

        def mark_completed():
            notification["completed"] = completed.get()

        tk.Checkbutton(
            card,
            text=f'{notification["icon"]}  {notification["name"]}',
            variable=completed,
            command=mark_completed,
            font=("Segoe UI", 12, "bold"),
            fg="white",
            bg="#252a35",
            activebackground="#252a35",
            activeforeground="white",
            selectcolor="#343b49"
        ).pack(anchor="w")

        tk.Label(
            card,
            text=f'Otrzymano: {notification["time"]}',
            font=("Segoe UI", 9),
            fg="#929bad",
            bg="#252a35"
        ).pack(anchor="w", padx=27, pady=(4, 0))

    # ---------- FOOTER ----------

    def create_footer(self):

        footer = tk.Frame(
            self.root,
            bg="#222630",
            pady=12
        )

        footer.pack(fill="x", side="bottom")

        tk.Button(
            footer,
            text="Wyczyść obsłużone",
            command=self.clear_completed,
            bg="#343b49",
            fg="white",
            activebackground="#454e60",
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=12,
            pady=7
        ).pack()

    # ---------- NOTIFICATION LOGIC ----------

    def check_notifications(self):

        received = False

        while True:

            try:
                notification = self.notifications.get_nowait()

                self.pending.append(notification)
                received = True

            except Empty:
                break

        if received:

            # Show window
            self.root.deiconify()
            self.root.lift()

            # Bring window to foreground
            self.root.attributes("-topmost", True)

            self.root.after(
                1500,
                lambda: self.root.attributes("-topmost", False)
            )

            self.refresh_list()

        self.root.after(150, self.check_notifications)

    # ---------- REFRESH ----------

    def refresh_list(self):

        for widget in self.list_frame.winfo_children():
            widget.destroy()

        if not self.pending:

            tk.Label(
                self.list_frame,
                text="Brak nowych powiadomień",
                font=("Segoe UI", 11),
                fg="#737b8c",
                bg="#17191f"
            ).pack(pady=30)

            return

        for notification in self.pending:
            self.create_notification(notification)

    # ---------- CLEAR COMPLETED ----------

    def clear_completed(self):

        self.pending = [
            item for item in self.pending
            if not item.get("completed", False)
        ]

        self.refresh_list()
