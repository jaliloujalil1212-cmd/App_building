import json
import time


class Xbox360Controller:
    def __init__(self, name="Xbox 360 Controller"):
        self.name = name
        self.connected = True
        self.buttons = {
            "A": False,
            "B": False,
            "X": False,
            "Y": False,
            "LB": False,
            "RB": False,
            "START": False,
            "BACK": False,
            "GUIDE": False,
        }
        self.triggers = {"LT": 0.0, "RT": 0.0}
        self.sticks = {
            "left": {"x": 0.0, "y": 0.0},
            "right": {"x": 0.0, "y": 0.0},
        }
        self.dpad = {"up": False, "down": False, "left": False, "right": False}

    def press(self, button):
        if button in self.buttons:
            self.buttons[button] = True

    def release(self, button):
        if button in self.buttons:
            self.buttons[button] = False

    def set_stick(self, side, x, y):
        if side in self.sticks:
            self.sticks[side]["x"] = max(-1.0, min(1.0, float(x)))
            self.sticks[side]["y"] = max(-1.0, min(1.0, float(y)))

    def set_triggers(self, lt, rt):
        self.triggers["LT"] = max(0.0, min(1.0, float(lt)))
        self.triggers["RT"] = max(0.0, min(1.0, float(rt)))

    def snapshot(self):
        return {
            "controller": self.name,
            "connected": self.connected,
            "buttons": self.buttons,
            "triggers": self.triggers,
            "sticks": self.sticks,
            "dpad": self.dpad,
            "timestamp": int(time.time()),
        }


def run_demo():
    pad = Xbox360Controller()
    pad.press("A")
    pad.set_stick("left", 0.75, -0.40)
    pad.set_triggers(0.2, 0.9)
    print(json.dumps(pad.snapshot(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_demo()
