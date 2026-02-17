from winotify import Notification
import os

icon_path = os.path.abspath("logo.ico")  # MUST be absolute path


def send(message,duration="short"):
    toast = Notification(
        app_id="PyDuino IDE",
        title="PyDuino IDE",
        msg=message,
        icon=os.path.abspath("logo.ico"),      #  THIS is how you add the icon
        duration=duration
    )
    toast.show()