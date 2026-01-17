import psutil
import pynvml

class MemoryMonitor:
    def start(self):
        self.process = psutil.Process()
        self.ram_start = self.process.memory_info().rss

    def stop(self):
        self.ram_end = self.process.memory_info().rss
        self.peak_ram = (self.ram_end - self.ram_start) / (1024**2)
