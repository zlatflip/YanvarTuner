import base64, datetime, os, sys, threading, time
import serial, webview
from serial.tools import list_ports


def res(p):
    return os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), p)


class Api:
    def __init__(self):
        self.ser = None
        self.buf = []
        self.lock = threading.Lock()
        self.rec = None

    def ports(self):
        return [{"dev": p.device, "name": p.description} for p in list_ports.comports()]

    def open(self, port, baud):
        try:
            self.close()
            self.ser = serial.Serial(port, int(baud), timeout=0.05)
            threading.Thread(target=self._reader, daemon=True).start()
            return "ok"
        except Exception as e:
            return str(e)

    def close(self):
        s, self.ser = self.ser, None
        if s:
            try: s.close()
            except Exception: pass
        return "ok"

    def _reader(self):
        s = self.ser
        while s is not None and self.ser is s:
            try:
                d = s.read(512)
            except Exception:
                break
            if d:
                self._add("←", d)

    def _add(self, arrow, data):
        txt = "%s %s  |  %s\n" % (arrow, " ".join("%02X" % b for b in data),
                                  "".join(chr(b) for b in data if 32 <= b < 127))
        with self.lock:
            self.buf.append(txt)
            if self.rec:
                self.rec.write("%.3f %s" % (time.time(), txt)); self.rec.flush()

    def read(self):
        with self.lock:
            t, self.buf = "".join(self.buf), []
        return t

    def send(self, text):
        if not self.ser:
            return "Порт не открыт"
        t = text.strip()
        try:
            data = (t + "\r").encode() if t.upper().startswith("AT") else bytes(int(x, 16) for x in t.replace(",", " ").split())
            self.ser.write(data)
        except Exception as e:
            return "Ошибка: %s" % e
        self._add("→", data)
        return "ok"

    def record(self, on):
        if self.rec:
            self.rec.close(); self.rec = None
        if on:
            d = os.path.join(os.path.expanduser("~"), "Documents", "YanvarTuner"); os.makedirs(d, exist_ok=True)
            p = os.path.join(d, "session_%s.txt" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
            self.rec = open(p, "w", encoding="utf-8")
            return "Запись: " + p
        return "Запись остановлена."

    def save(self, name, b64):
        r = webview.windows[0].create_file_dialog(webview.SAVE_DIALOG, save_filename=name)
        if not r:
            return ""
        r = r[0] if isinstance(r, (list, tuple)) else r
        with open(r, "wb") as f:
            f.write(base64.b64decode(b64))
        return r


if __name__ == "__main__":
    webview.create_window("Январь Тюнер", res("web/index.html"), js_api=Api(), width=1250, height=820)
    webview.start(http_server=True)
