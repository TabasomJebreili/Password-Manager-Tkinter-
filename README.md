# Password Manager (Tkinter)

![password.png](password.png)

A simple offline password manager app built with Python and Tkinter.  
Securely stores your website passwords in a local JSON file and includes a built-in password generator.


## Features

- Add and save website, username, and password pairs
- Secure local storage using JSON
- Password generator (random, strong passwords)
- Search for saved credentials by website
- Copy password to clipboard (uses `pyperclip`)
- Simple, user-friendly GUI


## How to Use

1. Clone this repo and make sure `logo.png` is in the project folder.
2. Install requirements: pip install -r requirements.txt
3. Run the app: python main.py
4. Add your website/email/password, use the generator if needed, and click "Add".
5. Use the Search function to find saved credentials.


## Project Structure

- `main.py` – Main application
- `data.json` – Stores all saved passwords (auto-created)
- `logo.png` – App logo for GUI
- `demo.gif` – (Optional) GIF preview


## Note

This app is for personal/local use only.  
Do **not** use for sensitive or production-level password management without improvements.  
Your data stays on your device.


*Created by Tabasom*


