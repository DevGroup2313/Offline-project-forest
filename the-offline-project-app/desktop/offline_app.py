#!/usr/bin/env python3
# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. No copying, adaptation, redistribution, reverse
# engineering or commercial use without the author's written permission.
# See LICENCE.txt. Every distributed copy carries a build marker.
"""
The Offline Project, the desktop app (Mac and Windows), made from this repository's own kit (Lucerna's, November 2026).

A thin native-window shell around the site. All of the app is the site it carries (site/index.html and its folders, packed
by ../pack_site.py); this program serves those files from this computer only, at the app's own address
(127.0.0.1:42093, which no other of the owner's apps uses), and shows them in a window drawn by the system's own web view.
What you make in the apps it carries stays in your own profile, and the window opens again at the size and place it had.

Run it with:   python offline_app.py
"""

import json
import os
import sys
import threading

APP_NAME = "The Offline Project"
DEFAULT_WIDTH = 1360
DEFAULT_HEIGHT = 900
MIN_WIDTH = 480
MIN_HEIGHT = 600
APP_PORT = 42093          # the app's own address: Carpe Diem has 42049, Clavis 42071, the others 42001 and 42072 to 42087
DAY_GROUND = "#f8f5ef"    # the hall's own ground by Day and by Night (its theme-color)
NIGHT_GROUND = "#12101a"


def tell_user(text, title=APP_NAME):
    """Say something the person will actually see: a dialog on Windows and Mac, the terminal otherwise."""
    try:
        sys.stderr.write(text if text.endswith("\n") else text + "\n")
    except Exception:
        pass
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, str(text), str(title), 0x40)
            return
        except Exception:
            pass
    if sys.platform == "darwin":
        try:
            import subprocess
            body = str(text).replace("\\", "\\\\").replace('"', '\\"')
            head = str(title).replace('"', '\\"')
            subprocess.run(["osascript", "-e", 'display dialog "%s" with title "%s" buttons {"OK"} default button "OK"' % (body, head)],
                           check=False, timeout=120)
        except Exception:
            pass


def resource_path(rel):
    base = getattr(sys, "_MEIPASS", None) or os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, rel)


def find_site():
    """site/index.html, wherever PyInstaller put it (Contents/Resources on a Mac, beside the program on Windows)."""
    here_script = os.path.dirname(os.path.abspath(__file__))
    try:
        here_exe = os.path.dirname(os.path.abspath(sys.executable))
    except Exception:
        here_exe = here_script
    rel = os.path.join("site", "index.html")
    for path in [resource_path(rel),
                 os.path.normpath(resource_path(os.path.join("..", "Resources", rel))),
                 os.path.join(here_exe, rel),
                 os.path.join(here_exe, "_internal", rel),
                 os.path.normpath(os.path.join(here_exe, "..", "Resources", rel)),
                 os.path.join(here_script, rel)]:
        if path and os.path.isfile(path):
            return path
    return None


def profile_dir():
    """Your own profile for the app: the web view's storage and the window's size, never the app's folder, so updating
    or uninstalling the app never touches what you made."""
    home = os.path.expanduser("~")
    if sys.platform.startswith("win"):
        base = os.environ.get("LOCALAPPDATA") or os.path.join(home, "AppData", "Local")
    elif sys.platform == "darwin":
        base = os.path.join(home, "Library", "Application Support")
    else:
        base = os.environ.get("XDG_DATA_HOME") or os.path.join(home, ".local", "share")
    path = os.path.join(base, APP_NAME)
    try:
        os.makedirs(os.path.join(path, "storage"), exist_ok=True)
        return path
    except Exception:
        log_problem("profile_dir: could not create %r" % path)
        return None


def crash_log_path():
    try:
        base = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
        probe = os.path.join(base, ".offline_write_test")
        with open(probe, "w") as fh:
            fh.write("")
        os.remove(probe)
        return os.path.join(base, "offline_project_crash.log")
    except Exception:
        return os.path.join(os.path.expanduser("~"), "offline_project_crash.log")


def log_problem(tag, exc_info=None):
    """A fault leaves a note to read instead of vanishing."""
    import datetime
    import traceback
    try:
        with open(crash_log_path(), "a", encoding="utf-8") as fh:
            fh.write("\n=== %s  %s ===\n" % (datetime.datetime.now().isoformat(timespec="seconds"), tag))
            if exc_info:
                traceback.print_exception(exc_info[0], exc_info[1], exc_info[2], file=fh)
            elif sys.exc_info()[0] is not None:
                traceback.print_exc(file=fh)
    except Exception:
        pass


def system_dark():
    """True when the computer is set to its dark look, False when light, None when it cannot be told."""
    try:
        if sys.platform == "darwin":
            import subprocess
            r = subprocess.run(["defaults", "read", "-g", "AppleInterfaceStyle"], capture_output=True, text=True, timeout=5)
            return r.returncode == 0 and "dark" in (r.stdout or "").lower()
        if sys.platform.startswith("win"):
            import winreg
            k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize")
            v, _ = winreg.QueryValueEx(k, "AppsUseLightTheme")
            return int(v) == 0
    except Exception:
        return None
    return None


# ---------------------------------------------------------------- the window opens again as you left it
def load_place(profile):
    try:
        with open(os.path.join(profile, "window.json"), encoding="utf-8") as fh:
            p = json.load(fh)
        w, h = int(p.get("width", 0)), int(p.get("height", 0))
        if w < MIN_WIDTH or h < MIN_HEIGHT or w > 10000 or h > 10000:
            return {}
        place = {"width": w, "height": h}
        if p.get("x") is not None and p.get("y") is not None:
            x, y = int(p["x"]), int(p["y"])
            if on_a_screen(x, y, w):
                place.update(x=x, y=y)
        return place
    except Exception:
        return {}


def on_a_screen(x, y, w):
    """A place is kept only if the window's top edge would still be on one of this computer's screens."""
    try:
        import webview
        for s in (getattr(webview, "screens", None) or []):
            sx, sy = int(getattr(s, "x", 0) or 0), int(getattr(s, "y", 0) or 0)
            if sx - w + 80 <= x <= sx + s.width - 80 and sy <= y <= sy + s.height - 80:
                return True
        return False
    except Exception:
        return False


class Place:
    """Writes the window's size and place to window.json in your profile, a moment after it last changed."""

    def __init__(self, profile, start):
        self.profile, self.now, self.timer, self.lock = profile, dict(start), None, threading.Lock()

    def changed(self, **kv):
        with self.lock:
            self.now.update({k: int(v) for k, v in kv.items() if v is not None})
            if self.timer:
                self.timer.cancel()
            self.timer = threading.Timer(0.8, self.write)
            self.timer.daemon = True
            self.timer.start()

    def write(self):
        if not self.profile:
            return
        try:
            tmp = os.path.join(self.profile, "window.json.tmp")
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.now, fh)
            os.replace(tmp, os.path.join(self.profile, "window.json"))
        except Exception:
            log_problem("could not keep the window's size")


# ---------------------------------------------------------------- what the page may ask of the app
def save_bytes(win, name, mime, data_b64):
    """Write an exported file through the system's Save dialog (never the web view's own download path)."""
    import base64
    try:
        raw = base64.b64decode(data_b64 or "")
    except Exception:
        log_problem("save_bytes: undecodable payload")
        return False
    keep = " ._-()[]"
    safe = "".join(c for c in str(name or "download") if c.isalnum() or c in keep).strip() or "download"
    target, shown = None, False
    try:
        import webview
        if win is not None:
            shown = True
            res = win.create_file_dialog(webview.SAVE_DIALOG, save_filename=safe)
            if res:
                target = res if isinstance(res, str) else res[0]
    except Exception:
        log_problem("save_bytes: file dialog unavailable")
        shown, target = False, None
    if shown and not target:
        return "cancelled"
    if not target:
        d = os.path.join(os.path.expanduser("~"), "Downloads")
        target = os.path.join(d if os.path.isdir(d) else os.path.expanduser("~"), safe)
    try:
        with open(target, "wb") as fh:
            fh.write(raw)
        return target
    except Exception:
        log_problem("save_bytes: write failed")
        return False


def open_url(url):
    """A page of another site opens in your own browser, never inside the app."""
    url = str(url or "")
    if not (url.startswith("https://") or url.startswith("http://") or url.startswith("mailto:")):
        return False
    try:
        import webbrowser
        return bool(webbrowser.open(url))
    except Exception:
        log_problem("open_url")
        return False


class Api:
    """window.pywebview.api, the names the apps the site carries already look for."""

    def __init__(self, build):
        self.window, self.build = None, build

    def save_file(self, name, mime, data_b64):
        return save_bytes(self.window, name, mime, data_b64)

    def open_url(self, url):
        return open_url(url)

    def system_dark(self):
        return system_dark()

    def app_info(self):
        return {"app": APP_NAME, "build": self.build, "shell": "desktop", "platform": sys.platform}


def skip_server_name_lookup():
    """Start the page server without asking the network who this computer is (on macOS Sequoia that lookup asks to find
    devices on local networks, and the window stays blank while it waits: Carpe Diem build 1042)."""
    try:
        import http.server
        import socketserver

        def server_bind(self):
            socketserver.TCPServer.server_bind(self)
            host, port = self.server_address[:2]
            self.server_name = host
            self.server_port = port

        http.server.HTTPServer.server_bind = server_bind
    except Exception:
        log_problem("could not skip the page server's name lookup")


def show_shield_in_dock(dark):
    """On a Mac the Dock shows the shield by Day or by Night, as the computer is set when the app opens."""
    if sys.platform != "darwin":
        return
    try:
        pic = resource_path("dock-night.png" if dark else "dock-day.png")
        if not os.path.isfile(pic):
            return
        from AppKit import NSApplication, NSImage
        img = NSImage.alloc().initWithContentsOfFile_(pic)
        if img is not None:
            NSApplication.sharedApplication().setApplicationIconImage_(img)
    except Exception:
        log_problem("dock shield", sys.exc_info())


def build_number():
    try:
        with open(os.path.join(os.path.dirname(find_site()), "app-build.json"), encoding="utf-8") as fh:
            return str(json.load(fh).get("build", "1"))
    except Exception:
        return "1"


def main():
    skip_server_name_lookup()
    site = find_site()
    if not site:
        tell_user("The Offline Project could not find the site it carries (site/index.html).\n\nPlease download the app again.")
        sys.exit(1)
    try:
        import webview
    except BaseException:
        log_problem("import webview failed", sys.exc_info())
        tell_user("The Offline Project could not open its window: the part that draws it is missing.\n\nPlease download the app again.")
        sys.exit(1)
    try:
        webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True
        webview.settings["ALLOW_DOWNLOADS"] = True
    except Exception:
        pass
    try:
        import platform
        log_problem("start: python %s on %s %s | pywebview %s" % (platform.python_version(), platform.system(), platform.release(),
                                                                 getattr(webview, "__version__", "unknown")))
    except Exception:
        pass
    profile = profile_dir()
    dark = system_dark()
    place = load_place(profile) if profile else {}
    api = Api(build_number())
    try:
        window = webview.create_window(APP_NAME, site, js_api=api,
                                       width=place.get("width", DEFAULT_WIDTH), height=place.get("height", DEFAULT_HEIGHT),
                                       x=place.get("x"), y=place.get("y"), min_size=(MIN_WIDTH, MIN_HEIGHT),
                                       background_color=NIGHT_GROUND if dark else DAY_GROUND, text_select=True)
        api.window = window
    except BaseException:
        log_problem("create_window failed", sys.exc_info())
        tell_user("The Offline Project could not open its own window on this computer.\n\nDetails were written to:\n  %s" % crash_log_path())
        sys.exit(1)

    keeper = Place(profile, {"width": place.get("width", DEFAULT_WIDTH), "height": place.get("height", DEFAULT_HEIGHT),
                             "x": place.get("x"), "y": place.get("y")})
    try:
        window.events.resized += lambda width, height: keeper.changed(width=width, height=height)
        window.events.moved += lambda x, y: keeper.changed(x=x, y=y)
        window.events.closing += lambda: keeper.write()
    except Exception:
        log_problem("this pywebview cannot tell the window's size, so it opens at its first size each time")

    def _hook(exc_type, exc, tb):
        log_problem("uncaught", (exc_type, exc, tb))
        sys.__excepthook__(exc_type, exc, tb)
    sys.excepthook = _hook

    show_shield_in_dock(bool(dark))
    store = os.path.join(profile, "storage") if profile else None
    try:
        # private_mode=False and storage_path keep what you make between openings; the fixed port keeps the same address
        if store:
            webview.start(gui=None, debug=False, private_mode=False, storage_path=store, http_port=APP_PORT)
        else:
            webview.start(gui=None, debug=False, private_mode=False, http_port=APP_PORT)
    except TypeError:
        log_problem("webview.start refused private_mode or storage_path: this pywebview is too old to keep your work")
        webview.start(gui=None, debug=False)
    except Exception:
        log_problem("webview.start failed", sys.exc_info())
        tell_user("The Offline Project could not open its own window on this computer.\n\n"
                  "On Windows that usually means a missing Edge WebView2 runtime.\nDetails were written to:\n  %s" % crash_log_path())


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        log_problem("fatal")
        tell_user("The Offline Project stopped unexpectedly.\n\nDetails were written to:\n  %s" % crash_log_path())
        sys.exit(1)
