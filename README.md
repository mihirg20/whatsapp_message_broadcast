# WhatsApp Bulk Message Sender

A Python-based **WhatsApp Bulk Message Sender** with a simple **GUI interface** that allows users to:
- Type and send a single message to multiple contacts at once
- Attach images with the message
- Run easily without coding knowledge

This project uses **Selenium** to automate WhatsApp Web and **Tkinter** for the GUI.  
We also provide a **ready-to-use `.exe` file** (no Python required) for Windows users.

---

## ✨ Features
- ✅ Dark-themed GUI
- ✅ Type message with multi-line support
- ✅ Upload multiple images to send along with message
- ✅ Add multiple contacts (one per line)
- ✅ "Start Sending" button to send messages automatically
- ✅ Full instructions displayed in the app
- ✅ No coding skills required

---

## 📦 How to Use (Executable File)

1. Go to the [Releases](../../releases) section of this repository.  
2. Download the latest `.exe` file (**WhatsAppBulkSender.exe**) from the release assets.  
3. Run the `.exe` file on your Windows system.  
4. In the app:
   - Enter your message in the **Message box**  
   - (Optional) Attach images  
   - Enter contact numbers (with country code, one per line)  
   - Click **Start Sending**  
5. A **WhatsApp Web** window will open. Scan your QR code to log in.  
6. The program will automatically send your message to all listed contacts.  
7. ⚠️ Do not manually use the browser while the program is running.

---

## 🛠️ How to Run From Source (For Developers)

If you want to run the project directly from source:

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/whatsapp-bulk-sender.git
   cd whatsapp-bulk-sender

2. Install Dependencies
   ```bash
    pip install -r requirements.txt
3. Run the App
   
   python bulkMessageSender.py


##📦 Build EXE Yourself

If you want to create your own .exe.

    pip install pyinstaller
    pyinstaller --onefile --noconsole --icon=myicon.ico bulkMessageSender.py

The .exe will be generated inside the dist/ folder.

⚠️ Disclaimer

This project is for educational purposes only.
Use responsibly and avoid spamming users on WhatsApp. Misuse of this tool may violate WhatsApp's terms of service.

👨‍💻 Author

Developed by MIHIR
