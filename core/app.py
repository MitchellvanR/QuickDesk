from core.hotkeys import HotkeyManager

class QuickDesk:
    def __init__(self):
        self.hotkey_manager = HotkeyManager(on_exit=self.stop)
        self._running = True

    def run(self) -> None:
        """Starts the application."""
        self.hotkey_manager.start()
        while self._running:
            pass
    
    def stop(self) -> None:
        """Exits the applicataion."""
        self._running = False
        self.hotkey_manager.stop()