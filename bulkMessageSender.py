import os
import time
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ========== GLOBAL VARS ==========
selected_images = []

# ========== FUNCTIONS ==========

def add_images():
    """Open file dialog to select multiple images"""
    global selected_images
    files = filedialog.askopenfilenames(
        title="Select Images",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]
    )
    selected_images = list(files)
    if selected_images:
        image_list.delete(0, tk.END)
        for img in selected_images:
            image_list.insert(tk.END, os.path.basename(img))

def start_sending():
    """Start the WhatsApp automation"""
    message = message_box.get("1.0", tk.END).strip()
    contacts = contacts_box.get("1.0", tk.END).strip().splitlines()

    if not message and not selected_images:
        messagebox.showerror("Error", "Please enter a message or select images.")
        return

    if not contacts:
        messagebox.showerror("Error", "Please enter at least one contact.")
        return

    messagebox.showinfo("Info", "Opening WhatsApp Web... Please scan the QR code.")
    
    # Launch Selenium Chrome
    driver = webdriver.Chrome()
    driver.get("https://web.whatsapp.com")
    time.sleep(20)  # Wait for QR scan

    # Handle welcome popup (if exists)
    try:
        popup_ok = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='dialog']//button"))
        )
        popup_ok.click()
        time.sleep(2)
    except:
        print("No popup found, continuing...")


    # Loop contacts
    for contact in contacts:
        try:
            # Search contact
            search_box = driver.find_element(By.XPATH, '//div[@aria-label="Search input textbox"]')
            search_box.clear()
            search_box.send_keys(contact)
            time.sleep(2)
            search_box.send_keys(Keys.ENTER)
            time.sleep(2)

            # Send text message
            if message:
                msg_box = driver.find_element(By.XPATH, '//div[@aria-label="Type a message"]')
                msg_box.send_keys(message)
                msg_box.send_keys(Keys.ENTER)
                time.sleep(1)

            # Send images
            for img in selected_images:
                attach_btn = driver.find_element(By.XPATH, '//button[@title="Attach"]')
                attach_btn.click()
                time.sleep(1)

                file_input = driver.find_element(By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]')
                file_input.send_keys(img)
                time.sleep(2)

                send_btn = driver.find_element(By.XPATH, '//div[@aria-label="Send"]')
                send_btn.click()
                time.sleep(2)

            print(f"Message sent to {contact}")

        except Exception as e:
            print(f"Failed to send to {contact}: {e}")
            continue

    messagebox.showinfo("Done", "All messages sent!")
    driver.quit()

import tkinter as tk
from tkinter import filedialog, messagebox

# ========== GUI ==========
root = tk.Tk()
root.title("WhatsApp Bulk Sender by MIHIR")
root.geometry("730x600")
root.configure(bg="#1e1e1e")

# Dark theme settings
bg_color = "#1e1e1e"
fg_color = "#ffffff"
entry_bg = "#2d2d2d"
entry_fg = "#ffffff"
btn_bg = "#28a745"
btn_fg = "#ffffff"

# --- Make whole window scrollable ---
main_canvas = tk.Canvas(root, bg=bg_color, highlightthickness=0)
main_frame = tk.Frame(main_canvas, bg=bg_color)
scrollbar = tk.Scrollbar(root, orient="vertical", command=main_canvas.yview)
main_canvas.configure(yscrollcommand=scrollbar.set)

# scrollbar.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)
main_canvas.create_window((0, 0), window=main_frame, anchor="nw")

def on_configure(event):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))

main_frame.bind("<Configure>", on_configure)

# Allow mouse scroll on canvas
def _on_mouse_wheel(event):
    main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

root.bind_all("<MouseWheel>", _on_mouse_wheel)


# --- Auto-growing Text widget ---
def auto_grow_text(event, widget, min_height=4, max_height=15):
    lines = int(widget.index('end-1c').split('.')[0])
    if lines < min_height:
        lines = min_height
    elif lines > max_height:
        lines = max_height
    widget.config(height=lines)


# # Title banner
# title_frame = tk.Frame(main_frame, bg="#2c2c2c", height=60)
# title_frame.pack(fill="x")
# tk.Label(
#     title_frame,
#     text="WhatsApp Bulk Sender by MIHIR",
#     font=("Arial", 16, "bold"),
#     bg="#2c2c2c",
#     fg="white"
# ).pack(pady=10)


# Message box
tk.Label(main_frame, text="Enter Message:", font=("Arial", 12, "bold"), bg=bg_color, fg=fg_color).pack(anchor="w", padx=10, pady=5)
message_box = tk.Text(main_frame, width=70, height=4, wrap="word",
                      bg=entry_bg, fg=entry_fg, insertbackground="white", relief="flat", bd=5)
message_box.pack(padx=10, pady=5, fill="x")
message_box.bind("<KeyRelease>", lambda e: auto_grow_text(e, message_box))


# Image upload
def add_images_btn():
    files = filedialog.askopenfilenames(filetypes=[("Image files", "*.jpg *.png *.jpeg")])
    for f in files:
        image_list.insert(tk.END, f)

tk.Label(main_frame, text="Attach Images:", font=("Arial", 12, "bold"), bg=bg_color, fg=fg_color).pack(anchor="w", padx=10, pady=5)
tk.Button(main_frame, text="Add Images", command=add_images, bg="#444", fg="white").pack(padx=10, pady=5)
image_list = tk.Listbox(main_frame, height=5, width=70, bg=entry_bg, fg=entry_fg, selectbackground="#555")
image_list.pack(padx=10, pady=5, fill="x")


# Contacts box
tk.Label(main_frame, text="Enter Contacts (one per line):", font=("Arial", 12, "bold"), bg=bg_color, fg=fg_color).pack(anchor="w", padx=10, pady=5)
contacts_box = tk.Text(main_frame, width=70, height=4, wrap="word",
                       bg=entry_bg, fg=entry_fg, insertbackground="white", relief="flat", bd=5)
contacts_box.pack(padx=10, pady=5, fill="x")
contacts_box.bind("<KeyRelease>", lambda e: auto_grow_text(e, contacts_box))


# Start button
def start_sending_btn():
    message = message_box.get("1.0", tk.END).strip()
    contacts = contacts_box.get("1.0", tk.END).strip().splitlines()
    if not message or not contacts:
        messagebox.showerror("Error", "Please enter message and contacts before starting.")
        return
    messagebox.showinfo("Success", "Automation will start now!")

start_btn = tk.Button(main_frame, text="Start Sending", font=("Arial", 12, "bold"),
                      bg=btn_bg, fg=btn_fg, command=start_sending)
start_btn.pack(pady=20)


# Info section
info_text = (
    "⚠️ How to Use:\n"
    "1. Type your message above. You can also attach images.\n"
    "2. Enter contact names (exactly as saved in WhatsApp) one per line.\n"
    "3. Click 'Start Sending' to begin.\n\n"
    "⚠️ Do NOT click or type anything in the browser while program runs.\n"
    "   Let the automation finish sending messages.\n"
    "You can minimize the window and go about your other task while the program runs..\n\n"
)
tk.Label(main_frame, text=info_text, font=("Arial", 10), bg=bg_color, fg="#cccccc", justify="left", wraplength=720).pack(padx=10, pady=10, anchor="w")

# Info section
info_text = (
    "IF YOU FOUND THIS HELPFUL THEN PLEASE LET ME KNOW."
)
tk.Label(main_frame, text=info_text, font=("Arial", 10), bg=bg_color, fg="#cccccc", justify="center", wraplength=720).pack(padx=10, pady=10, anchor="w")

root.mainloop()
