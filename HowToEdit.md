# How to Edit This Project (PyDuino)

This repo is large and can be tricky to modify. This guide explains how to navigate, where to look, and how to make safe edits.

## Quick Start
1. Run the app with a known Python:
   - `C:\Users\bismi\AppData\Local\Programs\Python\Python310\python.exe PYDUINOide.py`
2. If it crashes, copy the full traceback and the action that caused it.
3. Fix one error at a time, then run again.

## Repo Map (High Level)
- `PYDUINOide.py`: Main application (most logic lives here).
- `helpers/`: Supporting scripts and utilities.
- `assets/`: Settings, UI assets, data files.
- `libs/`, `libraries/`: Arduino-related code and resources.

## Editing Workflow (Recommended)
1. Locate the error line in `PYDUINOide.py`.
2. Open 50-100 lines around it to understand scope.
3. Fix the smallest thing that makes the error go away.
4. Re-run the app and repeat.

## Common Error Types and What to Do
- **IndentationError**
  - Fix the indentation at the exact line.
  - Check for accidental out-of-class code blocks.
- **ModuleNotFoundError**
  - Install the missing package with the same Python used to run the app.
  - Example:
    - `C:\Users\bismi\AppData\Local\Programs\Python\Python310\python.exe -m pip install pyserial`
- **UnicodeEncodeError / cp1252**
  - Force UTF-8 for child processes:
    - `PYTHONUTF8=1`
    - `PYTHONIOENCODING=utf-8`

## Where to Edit
- **UI and dialogs**: search for Qt widget classes inside `PYDUINOide.py`.
- **Auth flow**: search for `AuthDialog` in `PYDUINOide.py`.
- **AI logic**: search for `AIWorker` and `send_message`.
- **Serial monitor**: search for `Serial` and `list_ports`.

## Safe Edit Rules
- Make small, localized changes.
- Avoid broad refactors unless needed.
- Don’t remove code you don’t understand.
- Keep logs and errors intact for debugging.

## How to Report Issues (Discord / GitHub)
Include:
- **Exact error text** (full traceback).
- **Action that caused it** (clicks / menu path).
- **Python version used** (path).
- **Operating system** (Windows version).
- **Any recent changes** you made.

Example report:
```
Error:
Traceback (most recent call last):
  File "PYDUINOide.py", line 9789, in ...
IndentationError: unexpected indent

Action:
Clicked "Send Code" in Auth dialog.

Python:
C:\Users\bismi\AppData\Local\Programs\Python\Python310\python.exe

OS:
Windows 11 23H2
```

## Tips for Contributors
- Use `rg` (ripgrep) to search:
  - `rg -n "AuthDialog" PYDUINOide.py`
- When changing behavior, leave a short comment if it isn’t obvious.
- Keep paths Windows-friendly (avoid `/` only paths where possible).

## Contact / Support
If you’re unsure where to edit, open an issue with the error and the exact steps to reproduce it.
