import subprocess

arduino_cli = "arduino-cli.exe"

commands = [
    [arduino_cli, "core", "update-index"],
    [arduino_cli, "core", "install", "arduino:avr"]
]

for cmd in commands:
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    print(result.stdout)
    if result.stderr:
        print("Error:", result.stderr)
    
    if result.returncode != 0:
        print(f"Command failed: {' '.join(cmd)}")
        break