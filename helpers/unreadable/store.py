from cryptography.fernet import Fernet
import os

KEY_FILE = "master.key"


# ---------- KEY ----------
def _load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    return open(KEY_FILE, "rb").read()


def _get_fernet():
    return Fernet(_load_key())


# ---------- STORE ----------
def store(file, text, append=True, write=True):
    """
    file   -> filename to store encrypted data
    text   -> string to store
    append -> append to existing data (default True)
    write  -> overwrite file completely (if True, ignores append)
    """

    fernet = _get_fernet()

    # Read existing data if appending
    existing_text = ""
    if append and not write and os.path.exists(file):
        try:
            with open(file, "rb") as f:
                encrypted = f.read()
                existing_text = fernet.decrypt(encrypted).decode()
        except:
            existing_text = ""

    # Decide final content
    if write:
        final_text = text
    elif append:
        final_text = existing_text + text
    else:
        final_text = text

    encrypted = fernet.encrypt(final_text.encode())

    with open(file, "wb") as f:
        f.write(encrypted)

    return True


# ---------- READ ----------
def read(file):
    """
    Reads and decrypts stored file
    Returns string or None if failed
    """

    if not os.path.exists(file):
        return None

    fernet = _get_fernet()

    try:
        with open(file, "rb") as f:
            encrypted = f.read()
        return fernet.decrypt(encrypted).decode()
    except:
        return None


# ---------- DEMO ----------
if __name__ == "__main__":
    store("data.sec", "Hello ", append=True, write=False)
    store("data.sec", "World!", append=True, write=False)

    print(read("data.sec"))
