"""A fake `microbit` module so your code can be imported and tested on your laptop.

Keep this file in the same folder as your project. It ONLY lets
`python3.14 test_<project>.py` import your file. Nothing here lights up or
beeps, and every sensor returns a default.
"""
from typing import ClassVar

_now_ms = 0


def sleep(ms: int) -> None:
    global _now_ms
    _now_ms += ms


def running_time() -> int:
    return _now_ms


def temperature() -> int:
    return 21


def panic(code: int = 0) -> None:
    raise RuntimeError("panic " + str(code))


def reset() -> None:
    pass


class Image:
    HEART: ClassVar["Image"]
    HAPPY: ClassVar["Image"]
    SAD: ClassVar["Image"]
    YES: ClassVar["Image"]
    NO: ClassVar["Image"]
    ARROW_N: ClassVar["Image"]
    ARROW_E: ClassVar["Image"]
    ARROW_S: ClassVar["Image"]
    ARROW_W: ClassVar["Image"]
    SKULL: ClassVar["Image"]
    SQUARE: ClassVar["Image"]
    SQUARE_SMALL: ClassVar["Image"]
    DIAMOND: ClassVar["Image"]
    DIAMOND_SMALL: ClassVar["Image"]
    TARGET: ClassVar["Image"]
    SWORD: ClassVar["Image"]
    CHESSBOARD: ClassVar["Image"]
    GHOST: ClassVar["Image"]
    SNAKE: ClassVar["Image"]
    TRIANGLE: ClassVar["Image"]
    SMILE: ClassVar["Image"]
    CONFUSED: ClassVar["Image"]
    ASLEEP: ClassVar["Image"]
    SURPRISED: ClassVar["Image"]
    MUSIC_QUAVER: ClassVar["Image"]
    PACMAN: ClassVar["Image"]
    STICKFIGURE: ClassVar["Image"]
    DUCK: ClassVar["Image"]

    def __init__(self, *args: object) -> None:
        self.args = args

    def __repr__(self) -> str:
        return "Image" + repr(self.args)


for _name in ("HEART", "HAPPY", "SAD", "YES", "NO", "ARROW_N", "ARROW_E",
              "ARROW_S", "ARROW_W", "SKULL", "SQUARE", "SQUARE_SMALL",
              "DIAMOND", "DIAMOND_SMALL", "TARGET", "SWORD", "CHESSBOARD",
              "GHOST", "SNAKE", "TRIANGLE", "SMILE", "CONFUSED", "ASLEEP",
              "SURPRISED", "MUSIC_QUAVER", "PACMAN", "STICKFIGURE", "DUCK"):
    setattr(Image, _name, Image(_name))


class _Display:
    def __init__(self) -> None:
        self.pixels: dict[tuple[int, int], int] = {}

    def show(self, value: Image | str | int | float, delay: int = 400,
             wait: bool = True, loop: bool = False,
             clear: bool = False) -> None:
        pass

    def scroll(self, text: str | int | float, delay: int = 150,
               wait: bool = True, loop: bool = False) -> None:
        pass

    def clear(self) -> None:
        self.pixels = {}

    def set_pixel(self, x: int, y: int, value: int) -> None:
        if not (0 <= x < 5 and 0 <= y < 5):
            raise ValueError("index out of bounds")
        if not (0 <= value <= 9):
            raise ValueError("brightness out of bounds")
        self.pixels[(x, y)] = value

    def get_pixel(self, x: int, y: int) -> int:
        return self.pixels.get((x, y), 0)

    def read_light_level(self) -> int:
        return 128

    def on(self) -> None:
        pass

    def off(self) -> None:
        pass

    def is_on(self) -> bool:
        return True


class _Button:
    def is_pressed(self) -> bool:
        return False

    def was_pressed(self) -> bool:
        return False

    def get_presses(self) -> int:
        return 0


class _TouchPin:
    def is_touched(self) -> bool:
        return False


class _Accelerometer:
    def get_x(self) -> int:
        return 0

    def get_y(self) -> int:
        return 0

    def get_z(self) -> int:
        return -1024

    def get_values(self) -> tuple[int, int, int]:
        return (0, 0, -1024)

    def get_strength(self) -> int:
        return 1024

    def current_gesture(self) -> str:
        return "face up"

    def is_gesture(self, name: str) -> bool:
        return name == "face up"

    def was_gesture(self, name: str) -> bool:
        return False


class _Compass:
    def calibrate(self) -> None:
        pass

    def is_calibrated(self) -> bool:
        return True

    def heading(self) -> int:
        return 0


class SoundEvent:
    LOUD = "loud"
    QUIET = "quiet"


class _Microphone:
    def sound_level(self) -> int:
        return 0

    def current_event(self) -> str | None:
        return None

    def was_event(self, event: str) -> bool:
        return False


display = _Display()
button_a = _Button()
button_b = _Button()
pin_logo = _TouchPin()
accelerometer = _Accelerometer()
compass = _Compass()
microphone = _Microphone()
