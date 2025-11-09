import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, END

HOST = "127.0.0.1"
PORT = 55555

class ChatClientGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Chat Application")
        self.window.geometry("400x500")

        self.chat_area = scrolledtext.ScrolledText(self.window, wrap=tk.WORD)
        self.chat_area.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        self.chat_area.config(state='disabled')

        self.msg_entry = tk.Entry(self.window, font=("Arial", 12))
        self.msg_entry.pack(pady=5, padx=10, fill=tk.X)
        self.msg_entry.bind("<Return>", self.send_message)

        self.send_btn = tk.Button(self.window, text="Send", command=self.send_message)
        self.send_btn.pack(pady=5)

        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connect_to_server()

        self.nickname = input("Choose your nickname: ")
        self.client.send(self.nickname.encode())

        listen_thread = threading.Thread(target=self.receive_messages)
        listen_thread.daemon = True
        listen_thread.start()

        self.window.mainloop()

    def connect_to_server(self):
        try:
            self.client.connect((HOST, PORT))
        except:
            print("❌ Cannot connect to server. Start the server first.")
            exit()

    def send_message(self, event=None):
        msg = self.msg_entry.get()
        if msg.strip() == "":
            return

        full_message = f"{self.nickname}: {msg}"
        self.client.send(full_message.encode())

        self.msg_entry.delete(0, END)

    def receive_messages(self):
        while True:
            try:
                message = self.client.recv(1024).decode()
                self.show_message(message)
            except:
                print("❌ Disconnected from server")
                break

    def show_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(END, message + "\n")
        self.chat_area.yview(END)
        self.chat_area.config(state='disabled')

if __name__ == "__main__":
    ChatClientGUI()
