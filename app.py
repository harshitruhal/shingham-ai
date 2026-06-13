import os
import threading
import tkinter as tk
from tkinter import messagebox, ttk
from dotenv import load_dotenv
from agent import ask_ai

load_dotenv()

WINDOW_TITLE = "Live AI Agent"


class AgentApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry("700x520")
        self.root.resizable(False, False)

        self.build_ui()
        self.append_message("Shingham", "Hey! I'm Shingham, your personal AI assistant. Ask me anything!")

    def build_ui(self) -> None:
        frame = ttk.Frame(self.root, padding=12)
        frame.pack(fill=tk.BOTH, expand=True)

        self.chat_text = tk.Text(frame, wrap=tk.WORD, state=tk.DISABLED, width=80, height=24, bg="#1e1e1e")
        self.chat_text.grid(row=0, column=0, columnspan=2, sticky="nsew")

        scrollbar = ttk.Scrollbar(frame, command=self.chat_text.yview)
        scrollbar.grid(row=0, column=2, sticky="ns")
        self.chat_text.config(yscrollcommand=scrollbar.set)

        self.question_entry = ttk.Entry(frame, width=70)
        self.question_entry.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        self.question_entry.bind("<Return>", self.on_send)

        self.send_button = ttk.Button(frame, text="Send", command=self.on_send)
        self.send_button.grid(row=1, column=1, padx=(8, 0), pady=(12, 0))

        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)

    def append_message(self, sender: str, message: str) -> None:
        self.chat_text.config(state=tk.NORMAL)
        if sender == "Shingham":
           self.chat_text.tag_config("ai", foreground="white")
           self.chat_text.insert(tk.END, f"{sender}: {message}\n\n", "ai")
        else:
           self.chat_text.tag_config("user", foreground="red")
           self.chat_text.insert(tk.END, f"{sender}: {message}\n\n", "user")
        self.chat_text.see(tk.END)
        self.chat_text.config(state=tk.DISABLED)

    def on_send(self, event=None) -> None:
        question = self.question_entry.get().strip()
        if not question:
            return

        self.append_message("You", question)
        self.question_entry.delete(0, tk.END)
        self.send_button.config(state=tk.DISABLED)

        thread = threading.Thread(target=self.run_ai_response, args=(question,), daemon=True)
        thread.start()

    def run_ai_response(self, question: str) -> None:
        try:
            answer = ask_ai(question)
        except Exception as exc:
            answer = f"Error: {exc}"
        self.root.after(0, self.finish_response, answer)

    def finish_response(self, answer: str) -> None:
        self.append_message("Shingham", answer)
        self.send_button.config(state=tk.NORMAL)


def main() -> None:
    if not os.getenv("GROQ_API_KEY"):
        messagebox.showerror(WINDOW_TITLE, "Groq API key not found. Create a .env file with GROQ_API_KEY.")
        return

    root = tk.Tk()
    app = AgentApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()