"""Слой протокола ЭБУ. Намеренно без выдуманных команд: реализуется по документации блока и снятому обмену."""
import time


class EcuProtocol:
    channels = ["rpm", "zn", "uoz", "tps", "lambda", "knock"]  # имена для CSV (см. «Откатка»)

    def open(self, ser) -> bool:  # инициализация связи с блоком
        raise NotImplementedError

    def poll(self, ser) -> list:  # значения в порядке channels (nan, если недоступно)
        raise NotImplementedError


class CsvRecorder:
    """Пишет CSV (разделитель ';'), который читает вкладка «Откатка»."""
    def __init__(self, path, channels):
        self.f, self.t0 = open(path, "w", encoding="utf-8"), time.time()
        self.f.write("time;" + ";".join(channels) + "\n")

    def add(self, values):
        self.f.write("%.3f;" % (time.time() - self.t0) + ";".join("%.3f" % v for v in values) + "\n")

    def close(self):
        self.f.close()
