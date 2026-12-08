
import tkinter as tk
from tkinter import messagebox
import time

# Connect GUI with chatbot backend
try:
    from chatbot_py import chat
    BACKEND_ERROR = None
except Exception as error:
    chat = None
    BACKEND_ERROR = error


WINDOW_SIZE = "500x500"


class ChatInterface:

    def __init__(self, master):
        self.master = master

        self.master.title("MedBot - Healthcare Chatbot")
        self.master.geometry(WINDOW_SIZE)
        self.master.minsize(350, 400)

        self.bg = "#EEEEEE"
        self.fg = "#000000"
        self.text_bg = "#FFFFFF"
        self.font = "Verdana 10"

        self.create_menu()
        self.create_chat_interface()
        self.apply_theme("Default")

    # ---------------- MENU ----------------

    def create_menu(self):
        menu = tk.Menu(self.master)
        self.master.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="File", menu=file_menu)

        file_menu.add_command(label="Clear Chat", command=self.clear_chat)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.master.destroy)

        options = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Options", menu=options)

        font_menu = tk.Menu(options, tearoff=0)
        options.add_cascade(label="Font", menu=font_menu)

        for font in ["Verdana", "Times", "Helvetica", "Courier"]:
            font_menu.add_command(
                label=font,
                command=lambda f=font: self.change_font(f)
            )

        theme_menu = tk.Menu(options, tearoff=0)
        options.add_cascade(label="Color Theme", menu=theme_menu)

        for theme in ["Default", "Grey", "Blue", "Torque", "Hacker"]:
            theme_menu.add_command(
                label=theme,
                command=lambda t=theme: self.apply_theme(t)
            )

        help_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Help", menu=help_menu)

        help_menu.add_command(label="About MedBot", command=self.about)
        help_menu.add_command(label="Developers", command=self.developers)

    # ---------------- CHAT INTERFACE ----------------

    def create_chat_interface(self):

        self.text_frame = tk.Frame(self.master, bd=6)
        self.text_frame.pack(expand=True, fill=tk.BOTH)

        scrollbar = tk.Scrollbar(self.text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.text_box = tk.Text(
            self.text_frame,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=self.font,
            yscrollcommand=scrollbar.set,
            padx=6,
            pady=6
        )

        self.text_box.pack(expand=True, fill=tk.BOTH)
        scrollbar.config(command=self.text_box.yview)

        self.entry_frame = tk.Frame(self.master)
        self.entry_frame.pack(fill=tk.X, side=tk.BOTTOM)

        self.entry_field = tk.Entry(
            self.entry_frame,
            font=self.font
        )
        self.entry_field.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=6,
            pady=6
        )

        self.entry_field.bind("<Return>", self.send_message)

        self.send_button = tk.Button(
            self.entry_frame,
            text="Send",
            width=8,
            command=self.send_message
        )
        self.send_button.pack(side=tk.RIGHT, padx=6, pady=6)

        self.status_label = tk.Label(
            self.master,
            text="No messages sent.",
            font=("Verdana", 8)
        )
        self.status_label.pack(side=tk.BOTTOM, anchor=tk.W, padx=6)

    # ---------------- SEND MESSAGE ----------------

    def send_message(self, event=None):

        user_input = self.entry_field.get().strip()

        if not user_input:
            return

        self.display_message("You", user_input)
        self.entry_field.delete(0, tk.END)

        if chat is None:
            response = (
                "Chatbot backend could not be loaded. "
                "Please check chatbot_py.py and its dependencies. "
                f"Error: {BACKEND_ERROR}"
            )
        else:
            try:
                response = chat(user_input)

                if response is None:
                    response = "Sorry, I could not generate a response."

            except Exception as error:
                response = f"An error occurred: {error}"

        self.display_message("MedBot", str(response))

        current_time = time.strftime("%B %d, %Y at %I:%M %p")
        self.status_label.config(
            text="Last message sent: " + current_time
        )

    # ---------------- DISPLAY MESSAGE ----------------

    def display_message(self, sender, message):

        self.text_box.config(state=tk.NORMAL)

        self.text_box.insert(
            tk.END,
            f"{sender}: {message}\n\n"
        )

        self.text_box.config(state=tk.DISABLED)
        self.text_box.see(tk.END)

    # ---------------- CLEAR CHAT ----------------

    def clear_chat(self):

        self.text_box.config(state=tk.NORMAL)
        self.text_box.delete("1.0", tk.END)
        self.text_box.config(state=tk.DISABLED)

        self.status_label.config(text="No messages sent.")

    # ---------------- FONT SETTINGS ----------------

    def change_font(self, font):

        self.font = font + " 10"

        self.text_box.config(font=self.font)
        self.entry_field.config(font=self.font)

    # ---------------- COLOR THEMES ----------------

    def apply_theme(self, theme):

        themes = {
            "Default": {
                "bg": "#EEEEEE",
                "fg": "#000000",
                "text_bg": "#FFFFFF"
            },
            "Grey": {
                "bg": "#444444",
                "fg": "#FFFFFF",
                "text_bg": "#4F4F4F"
            },
            "Blue": {
                "bg": "#263B54",
                "fg": "#FFFFFF",
                "text_bg": "#1C2E44"
            },
            "Torque": {
                "bg": "#003333",
                "fg": "#FFFFFF",
                "text_bg": "#669999"
            },
            "Hacker": {
                "bg": "#0F0F0F",
                "fg": "#33FF33",
                "text_bg": "#0F0F0F"
            }
        }

        colors = themes[theme]

        self.bg = colors["bg"]
        self.fg = colors["fg"]
        self.text_bg = colors["text_bg"]

        self.master.config(bg=self.bg)
        self.text_frame.config(bg=self.bg)
        self.entry_frame.config(bg=self.bg)

        self.text_box.config(
            bg=self.text_bg,
            fg=self.fg,
            insertbackground=self.fg
        )

        self.entry_field.config(
            bg=self.text_bg,
            fg=self.fg,
            insertbackground=self.fg
        )

        self.send_button.config(
            bg=self.text_bg,
            fg=self.fg,
            activebackground=self.bg
        )

        self.status_label.config(
            bg=self.bg,
            fg=self.fg
        )

    # ---------------- ABOUT ----------------

    def about(self):

        messagebox.showinfo(
            "About MedBot",
            "MedBot v1.0\n\n"
            "A healthcare chatbot based on NLP and NLTK.\n"
            "Its interface is developed using Python Tkinter.\n\n"
            "This chatbot is for educational purposes only "
            "and is not a substitute for professional medical advice."
        )

    # ---------------- DEVELOPERS ----------------

    def developers(self):

        messagebox.showinfo(
            "Developers",
            "Original Project Developers:\n\n"
            "1. Samarth Kumar Pal\n"
            "2. Rakesh Kumar\n"
            "3. Amber Kakkar\n"
            "4. Akash Upadhyay"
        )


# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":

    root = tk.Tk()
    app = ChatInterface(root)

    root.mainloop()
