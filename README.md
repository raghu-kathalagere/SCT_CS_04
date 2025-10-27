# 🛡️ Python Keylogger Demo (Educational Use Only)

This project demonstrates a basic keylogger built in Python for educational and ethical testing purposes. It includes:

- ✅ Timestamped keystroke logging
- ✅ Encrypted log storage using `cryptography`
- ✅ Hidden log file (Windows)
- ✅ Auto-start on boot (Windows registry)
- ✅ Log viewer to decrypt and inspect entries

## ⚠️ Legal Disclaimer

This tool is intended **only for educational use** on machines you own or have explicit permission to test. Unauthorized use may violate privacy laws.

---

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
pip install pynput cryptography

2. Generate Encryption Key
python generate_key.py
*This creates key.key used for encrypting log

3. Run the Keylogger
python keylogger.py
*Logs are saved to key_log.txt (hidden on Windows)
*Auto-start is registered via Windows Registry

4. View Logs (Decrypted)
python decrypt_log.py

📚 License
MIT License — for educational use only.




