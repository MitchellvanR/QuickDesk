from pynput import keyboard

class HotkeyManager:    
    def __init__(self, on_exit=None):
        self.hotkeys = None
        self.on_exit = on_exit

    def _on_activate_l(self) -> None:
        """Activates alt+l action, which opens the list panel."""
        print('<alt>+l pressed, opening list panel')

    def _on_activate_x(self) -> bool:
        """Activates alt+x action, which exits the application."""
        print('<alt>+x pressed, exiting application')
        if self.on_exit:
            self.on_exit()

    def start(self) -> None:
        """Starts global hotkey listener."""
        self.hotkeys = keyboard.GlobalHotKeys({
            '<alt>+l': self._on_activate_l,
            '<alt>+x': self._on_activate_x
        })
        self.hotkeys.start()
        self.hotkeys.join()

    def stop(self) -> None:
        """Stops listening for global hotkeys."""
        if self.hotkeys:
            self.hotkeys.stop()