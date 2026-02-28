# 🔒 NEXUS CORE SYSTEM
### *Retro Sci-Fi Terminal Encryption System*

---
"The Company Owns Your Data. Forever."

![Static Badge](https://img.shields.io/badge/version-1.9.9-brightgreen)
![Static Badge](https://img.shields.io/badge/python-3.6%2B-blue)
![Static Badge](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20|%20Linux%20|%20macOS-lightgrey)
![Static Badge](https://img.shields.io/badge/cryptography-Fernet-ff69b4)

<img width="640" height="284" alt="nexus_core" src="https://github.com/user-attachments/assets/d6fb9ada-fa83-4879-b286-cb4fc373de32" />

---
## 🎭 *"Don't trust backups. Trust Nexus Core."*

**NEXUS CORE** is not just an encryption system.  
It's a dystopian corporate terminal that transforms file management into an immersive experience.

Inspired by 80s/90s mainframes and cyberpunk aesthetics, each session simulates a high-security environment of the fictional Nexus Core Company.

Your files aren't just protected — they're Company assets.  
And the Company never sleeps.

---

# ✨ FEATURES

| Category | Description |
|----------|-------------|
| 🔐 **Encryption** | AES-128 via Fernet + PBKDF2-HMAC-SHA256 (600,000 iterations) |
| 📂 **Compartments** | `critical/` (encrypted) and `public/` (general) |
| 🤖 **Total Immersion** | Glitch effects, dramatic loading, themed MOTD and corporate logs |
| 🛡️ **Automatic Lockdown** | Encrypts everything on exit or after 5 minutes of inactivity |
| 🚫 **Lockout System** | Progressive blocking after 3 failed attempts (5-25 minutes) |
| 📦 **Emergency Backup** | Creates encrypted `.zip.nc` files in `.backup/` |
| 📥 **Smart Processing** | Organizes `incoming/` by type: docs, assets, data, misc, library |
| 🎮 **Container Support** | Opens ZIP games/projects directly in workspace |
| 📊 **Integrated Logs** | Complete auditing with automatic rotation in `config/system.log` |
| 🔒 **RAM Password Wipe** | Secure memory cleanup after use |

---

# 🚀 Installation

## 📦 Download the Latest Release (Recommended)

Access the official releases page:

👉 https://github.com/ochoa-wuw/nexus_core_system/releases/latest

Or download the ZIP file directly:

👉 https://github.com/ochoa-wuw/nexus_core_system/releases/latest/download/nexus_core_system.zip

## 📦 Installation

After downloading:

1. Extract the `.zip` file  
2. Open the project folder  
3. Install the dependency:

```bash
pip install cryptography
```

---

## ▶️ Run

```bash
python main.py
```

---

## 🧪 Alternative Method (For Developers)

Clone the full repository:

```bash
git clone https://github.com/ochoa-wuw/nexus_core_system.git
cd nexus_core_system
```

---

# 🧠 First Access (Boot Sequence)

When running for the first time, the system:

- Displays a dramatic boot sequence with integrity checks  
- Creates the complete directory structure:

```
├── critical/           # Protected data (encrypted at rest)
│   ├── docs/           # Documents (.pdf, .txt, .md...)
│   ├── assets/         # Images (.jpg, .png, .gif...)
│   ├── data/           # Spreadsheets (.csv, .xlsx, .json...)
│   ├── misc/           # Other formats
│   └── library/        # ZIP containers (games/large projects)
├── incoming/           # Temporary deposit (entry point)
├── public/             # Non-sensitive files
├── .backup/            # Encrypted backups
├── .session/           # Temporary workspace (cleaned on exit)
└── config/             # Authentication, logs, and settings
```

- Displays dramatic Terms of Use (requires typing `"YES"`)  
- Requests registration (username + minimum 6-character password)  
- Generates `config/auth.dat` with PBKDF2 hash + salt  
- Creates `config/recovery_salt.dat` for emergency recovery  

---

# 🕹️ Terminal Commands

After login:

```
STATUS: ONLINE   | PROTECTED ASSETS: 42   | BACKUPS: 3
════════════════════════════════════════════
COMMANDS:
  critical   → Open protected compartment
  public     → Public files
  process    → Organize + Encrypt incoming/
  backup     → Emergency backup
  lock       → Manual lockdown
  verify     → Verify key
  logs       → System logs
  info       → About the system
  exit       → Quit
════════════════════════════════════════════
>>
```

---

# 📖 Command Details

## 🔐 critical / public

Interactive compartment navigation:

- Lists folders and `.nc` files with decrypted names  
- Numeric selection to open files/folders  
- ZIP files are extracted to a temporary workspace and re-encrypted afterward  

---

## 📥 process

Smart processing of the `incoming/` directory:

- Files: moved to subfolders according to extension  
- Folders: compressed to ZIP and moved to `library/` as containers  
- Automatic encryption after organization  

---

## 📦 backup

Complete backup generation:

- Creates a ZIP of `critical/`, `public/`, and configuration files  
- Encrypts the resulting ZIP  
- Saves it in `.backup/` with a timestamp  

---

## 🛡️ lock

Immediate lockdown:

- Mandatory confirmation by typing `LOCKDOWN`  
- Encrypts all new files  
- Displays completion message  

---

## 🔎 verify

Tests current key validity:

- Attempts to decrypt names of existing `.nc` files  
- Confirms whether the key works  

---

## 📊 logs

- Displays the last 20 lines of the system log  
- Automatic log rotation enabled  

---

## ℹ️ info

- Displays version information and copyright  

---

# 🔐 Security Architecture (Deep Dive)

## 1️⃣ Key Derivation — PBKDF2-HMAC-SHA256

- Password + installation-unique salt  
- **600,000 iterations**  
- Generates a 32-byte key for Fernet  

Salt location:

```
config/recovery_salt.dat
```

---

## 2️⃣ Symmetric Encryption — Fernet

- AES-128 in CBC mode with PKCS7 padding  
- HMAC for authentication and integrity  
- Content and filenames encrypted separately  
- Original names → encrypted → base64 → `.nc` extension  

---

## 3️⃣ Progressive Lockout System

| Attempts | Severity | Block Time |
|----------|----------|------------|
| 3        | Level 1  | 5 minutes  |
| 4        | Level 2  | 10 minutes |
| 5        | Level 3  | 15 minutes |
| 6        | Level 4  | 20 minutes |
| 7+       | Level 5  | 25 minutes |

- Personalized psychological messages per level  
- Detailed lockout logs stored in `config/.lockout_events`  

---

## 4️⃣ Credential Storage with Integrity

```json
{
    "version": "1.9.9",
    "username": "operator",
    "salt_b64": "...",
    "password_hash_b64": "...",
    "integrity": "sha256-hash"
}
```

- Integrity hash detects file tampering  
- UNIX `0600` permissions on all sensitive files  

---

## 5️⃣ RAM Password Wipe

```python
pwd_bytes = bytearray(master_password.encode('utf-8'))
ctypes.memset(..., 0, len(pwd_bytes))
```

- Secure memory cleanup after password usage  
- Silent fallback if `ctypes` is unavailable  

---

## 6️⃣ Automatic Lockdown

```
SESSION_TIMEOUT = 300 seconds (5 minutes)
```

- `signal.SIGINT` + `atexit` ensure encryption even on `CTRL+C`  
- Automatic cleanup of `.session/` directory on exit  

---

# 🎮 Container System

Large folders (games, projects) are automatically:

- Compressed to ZIP during `process`  
- Moved to `critical/library/`  
- Encrypted as `.zip.nc`  

When opened via the browser:

1. Extracted to `.session/workspace_name/`  
2. Re-compressed and re-encrypted after use  
3. Changes preserved in the original container  

---

# ⚠️ Known Limitations (Or Features?)

- 📏 Long names: base64 encryption may exceed filesystem limits  
- 🧠 Volatile memory: Python strings may leave RAM copies (mitigated with wipe)  
- ❌ No password recovery — lost password means lost assets  
- 💾 Files >2GB are ignored for memory safety (use ZIP containers instead)  

---

# 🛠️ Customization

## Settings

File: `config/settings.json`

```json
{
    "theme": "old"
}
```

Structure prepared for multiple future themes.

---

## System Messages

Edit `MOTD_LIST` in `core/config.py`:

```python
MOTD_LIST = [
    "Your custom message here.",
    "Another corporate message."
]
```

---

## Colors

Adjust ANSI variables in `core/config.py`:

```
GREEN, DIM_GREEN, DANGER, etc.
```

---

# 📊 Log System

- Automatic rotation: 5 files of 5MB each  
- `0600` permissions on all logs  

Registered events:

- Login (success/failure)  
- Lockdown (manual/automatic)  
- Backups  
- Encryption errors  
- Lockout events  

---

# 🧪 Tested On

- Windows 10/11 (CMD, PowerShell, Terminal)  
- Ubuntu 20.04 / 22.04  
- Fedora 38 / 39  
- macOS Monterey+ (Intel and Apple Silicon)  
- Termux (Android)  

---

# 🔄 File Lifecycle

```
incoming/ → process → critical/ (encrypted) → backup/.zip.nc
                     ↓
              Access via browser
                     ↓
              .session/ (decrypted)
                     ↓
              Re-encrypted on close
```

---

# 📜 License

MIT © 2026 Nexus Core Company (Fictional) / Galiard  

This project is an interactive work of fiction.  
Any resemblance to real corporate systems is purely coincidental.

Or is it.

---

# 🤝 Contribute

Pull requests and issues are welcome.

Suggestions for:

- New commands  
- Visual themes  
- Security improvements  
- Narrative immersion expansion  
- Support for additional file formats  

---

# ⚠️ Legal Notice

This tool is intended for personal and educational use.  
Not recommended for high-risk or enterprise environments.

The "Nexus Core Company" is a fictional entity created for immersive experience.
