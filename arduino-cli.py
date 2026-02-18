import requests
import zipfile
import io
import os

# GitHub API for latest Arduino CLI release
API_URL = "https://api.github.com/repos/arduino/arduino-cli/releases/latest"

print("Fetching latest Arduino CLI release info...")

resp = requests.get(API_URL)
resp.raise_for_status()
data = resp.json()

# Find Windows 64-bit ZIP asset
download_url = None
for asset in data["assets"]:
    name = asset["name"].lower()
    if "windows" in name and "64" in name and name.endswith(".zip"):
        download_url = asset["browser_download_url"]
        file_name = asset["name"]
        break

if not download_url:
    raise Exception("Windows 64-bit Arduino CLI not found in latest release.")

print(f"Downloading: {file_name}")
zip_resp = requests.get(download_url)
zip_resp.raise_for_status()

print("Extracting arduino-cli.exe...")

with zipfile.ZipFile(io.BytesIO(zip_resp.content)) as z:
    for file in z.namelist():
        if file.endswith("arduino-cli.exe"):
            z.extract(file, ".")
            # Move exe to current folder (optional)
            if "/" in file:
                os.rename(file, "arduino-cli.exe")
            break

print("Done! arduino-cli.exe downloaded successfully.")
