from datetime import datetime

class DebugTracer:
    def __init__(self, enabled=True):
        self.enabled = enabled
    
    def log(self, tag, data):
        if not self.enabled: return

        ts = datetime.now().strftime("%H:%M:%S")
        print(f"[{ts}] [{tag}]")
        print(data)
        print("-" * 50)