import subprocess
import os
import shutil
import time
import serial.tools.list_ports

arduino_cli = "arduino-cli.exe"


# =========================
# Custom Error Class
# =========================
class ArduinoError(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message


def _wait_while_paused(should_pause):
    if not callable(should_pause):
        return
    while should_pause():
        time.sleep(0.1)


def _execute_cmd(cmd, should_cancel=None, should_pause=None):
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    output_lines = []
    try:
        while True:
            if callable(should_cancel) and should_cancel():
                try:
                    process.terminate()
                    process.wait(timeout=2)
                except Exception:
                    try:
                        process.kill()
                    except Exception:
                        pass
                raise ArduinoError("Operation canceled by user.")

            _wait_while_paused(should_pause)

            line = process.stdout.readline() if process.stdout else ""
            if line:
                output_lines.append(line.rstrip("\r\n"))
            elif process.poll() is not None:
                break

        rc = process.wait()
        output = "\n".join(output_lines).strip()
        if rc != 0:
            raise ArduinoError(output or "Command failed.")
        return output
    finally:
        try:
            if process.stdout:
                process.stdout.close()
        except Exception:
            pass


# =========================
# Error Wrapper Algorithm
# =========================
def error_guard(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ArduinoError:
            raise
        except Exception as e:
            raise ArduinoError(f"[{func.__name__}] Unexpected error:\n{e}")
    return wrapper


# =========================
# 1. Find Arduino Port
# =========================
@error_guard
def find_arduino_port():
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if "Arduino" in port.description or "CH340" in port.description:
            return port.device
    raise ArduinoError("Arduino not detected on any COM port.")


# =========================
# 2. Install Libraries
# =========================
@error_guard
def install_libraries(libraries, should_cancel=None, should_pause=None):
    for lib in libraries:
        if callable(should_cancel) and should_cancel():
            raise ArduinoError("Operation canceled by user.")
        _wait_while_paused(should_pause)
        cmd = [arduino_cli, "lib", "install", lib]
        try:
            _execute_cmd(cmd, should_cancel=should_cancel, should_pause=should_pause)
        except ArduinoError as e:
            raise ArduinoError(f"Failed to install library '{lib}':\n{e.message}")


# =========================
# 3. Install External Libraries
# =========================
@error_guard
def install_external_libraries(sketch_path, external_libraries):
    sketch_dir = os.path.dirname(sketch_path)

    for lib_path in external_libraries:
        if not os.path.exists(lib_path):
            raise ArduinoError(f"External library not found: {lib_path}")

        lib_name = os.path.basename(lib_path)
        dest_path = os.path.join(sketch_dir, lib_name)

        try:
            shutil.copy2(lib_path, dest_path)
        except Exception as e:
            raise ArduinoError(f"Failed copying {lib_name}:\n{e}")


# =========================
# 4. Compile Sketch
# =========================
@error_guard
def compile_sketch(sketch_path, fqbn, build_flags=None, should_cancel=None, should_pause=None):
    cmd = [
        arduino_cli,
        "compile",
        "--fqbn",
        fqbn,
        sketch_path
    ]
    if build_flags:
        cmd.extend(build_flags.split())
    try:
        _execute_cmd(cmd, should_cancel=should_cancel, should_pause=should_pause)
    except ArduinoError as e:
        raise ArduinoError(f"Compilation failed:\n{e.message}")


# =========================
# 5. Upload Sketch
# =========================
@error_guard
def upload_sketch(sketch_path, port, fqbn, should_cancel=None, should_pause=None):
    if not port:
        port = find_arduino_port()
    cmd = [
        arduino_cli,
        "upload",
        "-p",
        port,
        "--fqbn",
        fqbn,
        sketch_path
    ]
    try:
        _execute_cmd(cmd, should_cancel=should_cancel, should_pause=should_pause)
    except ArduinoError as e:
        raise ArduinoError(f"Upload failed:\n{e.message}")


# =========================
# Main Runner
# =========================
def run(
    sketch,
    add_library=None,
    add_external_library=None,
    fqbn=None,
    port=None,
    build_flags=None,
    should_cancel=None,
    should_pause=None,
):
    try:
        if add_library:
            install_libraries(add_library, should_cancel=should_cancel, should_pause=should_pause)

        if add_external_library:
            install_external_libraries(sketch, add_external_library)

        fqbn = fqbn or "arduino:avr:uno"
        compile_sketch(sketch, fqbn, build_flags, should_cancel=should_cancel, should_pause=should_pause)
        upload_sketch(sketch, port, fqbn, should_cancel=should_cancel, should_pause=should_pause)

        return "✅ Build & Upload Successful"

    except ArduinoError as e:
        return f"❌ ERROR:\n{e.message}"
