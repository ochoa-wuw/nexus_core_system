import os
import sys
import time
import zipfile
import base64
import hashlib
import getpass
import subprocess
import random
import pickle
from pathlib import Path
from datetime import datetime
from cryptography.fernet import Fernet

# ========= CONFIG ========= #
VERSION = "1.5.0"

BASE_DIR = Path(__file__).parent
CRITICAL_DIR = BASE_DIR / "critical"
PUBLIC_DIR = BASE_DIR / "public"
BACKUP_DIR = BASE_DIR / ".backup"
CONFIG_DIR = BASE_DIR / "config"
SALT_FILE = CONFIG_DIR / "salt.bin"
LOG_FILE = CONFIG_DIR / "system.log"
AUTH_FILE = CONFIG_DIR / "auth.dat"

# ========= RETRO SCI-FI COLORS ========= #
GREEN = "\033[92m"
DIM_GREEN = "\033[32m"
RESET = "\033[0m"
BOLD = "\033[1m"

# ========= CORPORATE MOTD ========= #
MOTD_LIST = [
    "Remember: your assets are more important than your personal life.",
    "Productivity or extinction. The choice is yours, Operator.",
    "The Nexus Core Company never sleeps. Neither should you.",
    "All files are monitored. All errors are logged.",
    "Filing away is temporary. Encryption is forever.",
    "Welcome back, Operator. The Company was waiting for you.",
    "Don't trust backups. Trust Nexus Core.",
]

# ========= VISUAL ========= #
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def type_effect(text, delay=0.018, slow=False):
    d = 0.028 if slow else delay
    for c in text:
        print(c, end="", flush=True)
        time.sleep(d)
    print()

def glitch_text(text, intensity=2):
    for _ in range(intensity):
        print(GREEN + text + RESET, end="\r")
        time.sleep(0.08)
        print(DIM_GREEN + text.replace("O", "0").replace("A", "4") + RESET, end="\r")
        time.sleep(0.12)
    print(GREEN + text + RESET)

def loading_bar(label="PROCESSING", steps=20, speed=0.09):
    for i in range(steps + 1):
        bar = "█" * i + "░" * (steps - i)
        pct = int(i / steps * 100)
        print(f"\r{GREEN}>> {label} [{bar}] {pct}% {RESET}", end="", flush=True)
        time.sleep(speed)
    print(RESET)

def get_current_time():
    return datetime.now().strftime("%H:%M:%S   %d/%m/%Y")

# ========= BOOT ========= #
def boot_sequence():
    clear()
    print(GREEN + "═" * 78 + RESET)
    type_effect("   I N I T I A L I Z I N G   N E X U S   C O R E   S Y S T E M", delay=0.032, slow=True)
    print(GREEN + "═" * 78 + RESET)
    time.sleep(0.8)

    loading_bar("MEMORY INTEGRITY CHECK", speed=0.11)
    time.sleep(0.5)
    loading_bar("CRYPTOGRAPHIC MODULE  ", speed=0.10)
    time.sleep(0.6)
    loading_bar("COMPANY OVERSIGHT LINK", speed=0.12)
    time.sleep(0.7)

    motd = random.choice(MOTD_LIST)
    type_effect(DIM_GREEN + f">> MESSAGE OF THE DAY: {motd} <<" + RESET, delay=0.022)
    print()
    type_effect(GREEN + f"NEXUS CORE COMPANY © 1987-2026  v{VERSION}" + RESET, delay=0.015)
    print(GREEN + "═" * 78 + RESET + "\n")
    time.sleep(1.2)

# ========= SYSTEM ========= #
def init_dirs():
    for d in [CRITICAL_DIR, PUBLIC_DIR, BACKUP_DIR, CONFIG_DIR]:
        d.mkdir(exist_ok=True)

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {msg}\n")

def get_salt():
    if not SALT_FILE.exists():
        SALT_FILE.write_bytes(os.urandom(16))
    return SALT_FILE.read_bytes()

# ========= INITIAL SETUP (FIRST RUN) ========= #
def first_time_setup():
    clear()
    print(GREEN + "═" * 70 + RESET)
    type_effect("   FIRST TIME SETUP - ACCESS CONFIGURATION", delay=0.025, slow=True)
    print(GREEN + "═" * 70 + RESET)
    time.sleep(1.0)

    type_effect(">> Creating access credentials for Nexus Core <<", slow=True)
    time.sleep(0.8)

    while True:
        user = input(DIM_GREEN + "\nChoose a username: " + RESET).strip().lower()
        if len(user) < 3:
            print(DIM_GREEN + "Username too short (minimum 3 characters)." + RESET)
            continue
        break

    while True:
        pwd1 = getpass.getpass(DIM_GREEN + "Enter your password: " + RESET)
        pwd2 = getpass.getpass(DIM_GREEN + "Confirm password: " + RESET)
        if pwd1 != pwd2:
            type_effect(DIM_GREEN + "Passwords don't match. Try again." + RESET)
            continue
        if len(pwd1) < 6:
            type_effect(DIM_GREEN + "Password too short (minimum 6 characters)." + RESET)
            continue
        break

    # Save securely (never the password in plain text)
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac("sha256", pwd1.encode(), salt, 200_000, dklen=32)

    auth_data = {
        "username": user,
        "salt": salt,
        "password_hash": password_hash
    }

    with open(AUTH_FILE, "wb") as f:
        pickle.dump(auth_data, f)

    type_effect(GREEN + "\n>> Credentials created successfully! <<" + RESET, slow=True)
    time.sleep(1.5)
    return user, pwd1

def load_credentials():
    if not AUTH_FILE.exists():
        return None
    try:
        with open(AUTH_FILE, "rb") as f:
            return pickle.load(f)
    except:
        return None

# ========= LOGIN ========= #
def login():
    boot_sequence()
    
    cred = load_credentials()

    if not cred:  # FIRST RUN
        username, master_password = first_time_setup()
        return master_password

    # Normal runs
    attempts = 0
    while attempts < 3:
        print(GREEN + "\n>> AUTHENTICATION REQUIRED - LEVEL 4 <<" + RESET)
        user = input(DIM_GREEN + "USERNAME: " + RESET).lower().strip()
        pwd = getpass.getpass(DIM_GREEN + "ACCESS CODE: " + RESET)

        computed_hash = hashlib.pbkdf2_hmac("sha256", pwd.encode(), cred["salt"], 200_000, dklen=32)

        if user == cred["username"] and computed_hash == cred["password_hash"]:
            type_effect(GREEN + BOLD + ">> ACCESS GRANTED - WELCOME BACK, OPERATOR <<" + RESET, slow=True)
            time.sleep(0.9)
            log(f"LOGIN GRANTED: {user}")
            return pwd   # correct password to derive Fernet key

        attempts += 1
        type_effect(DIM_GREEN + f">> ACCESS DENIED - ATTEMPT {attempts}/3 <<" + RESET)
        time.sleep(1.1)
    
    type_effect(GREEN + BOLD + ">> ACCESS PERMANENTLY BLOCKED <<" + RESET, slow=True)
    log("LOGIN FAILURE")
    sys.exit()

# ========= BACKUP & CRYPTO ========= #
def backup():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = BACKUP_DIR / f"backup_{timestamp}.zip"
    with zipfile.ZipFile(backup_file, "w", zipfile.ZIP_DEFLATED) as z:
        for file in CRITICAL_DIR.rglob("*"):
            if file.is_file():
                z.write(file, file.relative_to(CRITICAL_DIR))
    log("Backup created.")

def encrypt_all(fernet):
    files = list(CRITICAL_DIR.rglob("*"))
    total = len([f for f in files if f.is_file() and not f.suffix == ".nc"])
    if total == 0:
        print(DIM_GREEN + "No files to encrypt." + RESET)
        return
    print(GREEN + f">> ENCRYPTING {total} ASSETS <<" + RESET)
    for i, file in enumerate(files, 1):
        if file.is_file() and not file.suffix == ".nc":
            data = file.read_bytes()
            enc_data = fernet.encrypt(data)
            enc_name = fernet.encrypt(file.name.encode()).decode()
            new_file = file.parent / (enc_name + ".nc")
            new_file.write_bytes(enc_data)
            file.unlink()
            print(f"\r{GREEN}>> Progress: {i}/{total} {RESET}", end="", flush=True)
            time.sleep(0.04)
    print(RESET)
    log("Files encrypted.")

def decrypt_all(fernet):
    files = list(CRITICAL_DIR.rglob("*.nc"))
    total = len(files)
    if total == 0:
        print(DIM_GREEN + "No encrypted files found." + RESET)
        return
    print(GREEN + f">> DECRYPTING {total} ASSETS <<" + RESET)
    for i, file in enumerate(files, 1):
        data = file.read_bytes()
        dec_data = fernet.decrypt(data)
        original_name = fernet.decrypt(file.stem.encode()).decode()
        new_file = file.parent / original_name
        new_file.write_bytes(dec_data)
        file.unlink()
        print(f"\r{GREEN}>> Progress: {i}/{total} {RESET}", end="", flush=True)
        time.sleep(0.04)
    print(RESET)
    log("Files decrypted.")

# ========= METADATA ANALYZER ========= #
def metadata_analyzer():
    print(GREEN + "═" * 68 + RESET)
    type_effect("   A S S E T   A N A L Y Z E R   -   NEXUS CORE", delay=0.025, slow=True)
    print(GREEN + "═" * 68 + RESET)

    critical_files = list(CRITICAL_DIR.rglob("*"))
    nc_files = [f for f in critical_files if f.is_file() and f.suffix == ".nc"]
    normal_files = [f for f in critical_files if f.is_file() and f.suffix != ".nc"]

    total_size = sum(f.stat().st_size for f in critical_files if f.is_file()) / (1024*1024)

    print(DIM_GREEN + "CRITICAL COMPARTMENT STATUS" + RESET)
    print(f"   Decrypted files : {len(normal_files)}")
    print(f"   Encrypted files  : {len(nc_files)}")
    print(f"   Total size       : {total_size:.2f} MB")
    print(f"   Last modified    : {datetime.fromtimestamp(max((f.stat().st_mtime for f in critical_files if f.is_file()), default=0)).strftime('%d/%m/%Y %H:%M')}")
    print(f"   Current system time : {get_current_time()}")
    print(GREEN + "═" * 68 + RESET)

# ========= LIST AND OPEN ========= #
def list_and_open(directory):
    files = [f for f in directory.iterdir() if f.is_file()]
    if not files:
        print(DIM_GREEN + "No files found." + RESET)
        input(GREEN + "ENTER..." + RESET)
        return

    print(DIM_GREEN + f"\nAVAILABLE FILES ({len(files)}):" + RESET)
    for i, file in enumerate(files):
        size = file.stat().st_size / 1024
        mod = datetime.fromtimestamp(file.stat().st_mtime).strftime("%d/%m %H:%M")
        print(f"{i+1:2d} - {file.name:<35} {size:6.1f} KB   {mod}")
    
    choice = input(GREEN + "\n>> Number to open (ENTER to go back): " + RESET)
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(files):
            open_file(files[idx])

def open_file(path):
    try:
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform.startswith("linux"):
            subprocess.run(["xdg-open", path])
        elif sys.platform.startswith("darwin"):
            subprocess.run(["open", path])
    except Exception as e:
        print(DIM_GREEN + f"Error opening: {e}" + RESET)

# ========= MENU ========= #
def menu(fernet):
    while True:
        clear()
        print(GREEN + "═" * 78 + RESET)
        type_effect("   N E X U S   C O R E   -   O P E R A T I O N A L   T E R M I N A L", delay=0.028, slow=True)
        print(GREEN + "═" * 78 + RESET)
        
        print(DIM_GREEN + f"""
STATUS: ONLINE   |   USER: {load_credentials()['username'] if load_credentials() else 'new'}   |   QUOTA: 87%   |   ASSETS: SECURED
AVAILABLE COMMANDS:
  critical   → Protected Compartment
  public     → General Files
  status     → File and Metadata Analyzer
  logs       → Operation Logs
  lock       → Lockdown Protocol
  info       → System Information
  exit       → End Session
        """ + RESET)
        
        print(GREEN + ">> " + RESET, end="")
        cmd = input().lower().strip()

        if cmd == "critical":
            type_effect(GREEN + ">> ENTERING CRITICAL COMPARTMENT <<" + RESET, delay=0.022)
            list_and_open(CRITICAL_DIR)
        elif cmd == "public":
            type_effect(GREEN + ">> ACCESSING PUBLIC COMPARTMENT <<" + RESET, delay=0.022)
            list_and_open(PUBLIC_DIR)
        elif cmd == "status":
            metadata_analyzer()
            input(DIM_GREEN + "\nENTER to return to menu..." + RESET)
        elif cmd == "logs":
            if LOG_FILE.exists():
                type_effect(GREEN + ">> ACTIVITY LOG <<" + RESET)
                print(GREEN + LOG_FILE.read_text() + RESET)
                input(DIM_GREEN + "\nENTER to continue..." + RESET)
        elif cmd == "lock":
            type_effect(GREEN + ">> LOCKDOWN PROTOCOL INITIATED <<" + RESET)
            confirm = input(DIM_GREEN + "TYPE 'CONFIRM' TO PROCEED: " + RESET)
            if confirm.upper() == "CONFIRM":
                loading_bar("CREATING BACKUP", speed=0.08)
                backup()
                loading_bar("ENCRYPTING ASSETS", speed=0.09)
                encrypt_all(fernet)
                glitch_text("LOCKDOWN COMPLETE - ASSETS PROTECTED")
            else:
                type_effect(DIM_GREEN + ">> OPERATION CANCELLED <<" + RESET)
        elif cmd == "info":
            print(GREEN + f"""
Internal Encrypted Operating System
Nexus Core Company - Secure Assets Division
Version {VERSION}    |   Build: LEGACY-REBORN-1987
Protocol: Fernet + PBKDF2-SHA256
All sessions are monitored.
            """ + RESET)
            input(DIM_GREEN + "ENTER to return..." + RESET)
        elif cmd == "exit":
            type_effect(GREEN + ">> ENDING SESSION..." + RESET, delay=0.022)
            break
        else:
            type_effect(DIM_GREEN + ">> COMMAND NOT RECOGNIZED <<" + RESET)
        
        input(DIM_GREEN + "\nPress ENTER to continue..." + RESET)

# ========= MAIN ========= #
def main():
    init_dirs()

    master_password = login()

    salt = get_salt()
    key = hashlib.pbkdf2_hmac("sha256", master_password.encode(), salt, 200_000, dklen=32)
    key = base64.urlsafe_b64encode(key)
    fernet = Fernet(key)

    loading_bar("DECRYPTING ASSETS")
    decrypt_all(fernet)

    try:
        menu(fernet)
    finally:
        loading_bar("ACTIVATING LOCKDOWN")
        backup()
        encrypt_all(fernet)
        clear()
        glitch_text("NEXUS CORE LOCKDOWN COMPLETE - ASSETS PROTECTED")
        print(DIM_GREEN + "ALL RIGHTS RESERVED © 1987-2026 NEXUS CORE COMPANY" + RESET)
        log("System terminated.")

if __name__ == "__main__":
    main()
    # LEGACY DESIGN REBORN - v1.5.0 Secure #