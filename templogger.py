# Exercise 9 - Temperature logger (Chemical / Materials)
# Group: Matt Peng, Justin Yang
# NetIDs: wky5769, chp4463
#
# The board records its temperature every few seconds into its own data log.
# Warm it up (hold it or set it near a heat source) then let it
# cool. Press A for the current trend & B for a summary. Plug it in and open
# MY_DATA.HTM on the MICROBIT drive to download your data as a CSV after taking measurements.
#
# Note: temperature() reads the chip not the air so it changes slowly
# and only reads whole degrees.
from microbit import *
import log

LOG_EVERY_MS = 5000


def c_to_f(celsius: float) -> float:
    """Convert Celsius to Fahrenheit.

    Parameters
    ----------
    celsius : float

    Returns
    -------
    float
    """
    return 9 / 5 * celsius + 32


def moving_average(readings: list, k: int):
    """The averages of every k readings in a row as a generator.

    Parameters
    ----------
    readings : list[float]
    k : int
        Window size, at least 1.

    Yields
    ------
    float
        len(readings) - k + 1 averages (none if there are fewer than k readings).
    """
    if k < 1:
        raise ValueError("k < 1")

    for i in range (len(readings) - k + 1):
        subset = readings[i:i+k]
        yield sum(subset) / k

def trend(readings: list, k: int, tolerance: float) -> str:
    """Is it warming, cooling, or holding steady?

    Compares the average of the last k readings with the average of the k
    readings just before them.

    Parameters
    ----------
    readings : list[float]
    k : int
    tolerance : float
        Changes this small or smaller count as steady.

    Returns
    -------
    str
        "warming", "cooling", "steady", or "?" if there are fewer than 2*k
        readings.
    """
    if len(readings) < 2 * k:
        return "?"
    averages = list(moving_average(readings,k))
    change = averages[-1] - averages[-2]
    if abs(change) < tolerance:
        return "steady"
    if change < 0:
        return "cooling"
    return "warming"


class Summary:
    """Running minimum, maximum, and mean of the readings added so far.

    Stores only a count, a total, a min, and a max (the board has very
    little memory). NOT every reading.
    """

    def __init__(self) -> None:
        self.count = 0
        self.total = 0
        self.max = None
        self.min = None

    def add(self, value: float) -> None:
        if self.min is None or self.max is None:
            self.min = value
            self.max = value
        elif self.min > value:
            self.min = value
        elif self.max < value:
            self.max = value
        self.count += 1
        self.total += value

    def mean(self) -> float:
        """The mean so far.

        Raises
        ------
        ValueError
            If nothing has been added yet.
        """
        if self.count == 0:
            raise ValueError("Nothing added yet")
        return self.total / self.count

    def __str__(self) -> str:
        return "min " + str(self.min) + " max " + str(self.max) + " mean " + str(self.mean())


def main() -> None:
    log.set_labels("temp_c", "temp_f", timestamp=log.SECONDS)
    recent: list = []
    summary = Summary()
    last_log = -LOG_EVERY_MS
    while True:
        if running_time() - last_log >= LOG_EVERY_MS:
            last_log = running_time()
            t = temperature()
            log.add({"temp_c": t, "temp_f": c_to_f(t)})
            summary.add(t)
            recent = (recent + [t])[-20:]
            display.show(Image.DIAMOND_SMALL, wait=False)
            sleep(100)
            display.clear()
        if button_a.was_pressed():
            display.scroll(trend(recent, 5, 0.5))
        if button_b.was_pressed():
            display.scroll(str(summary))
        sleep(20)


if __name__ == "__main__":
    main()
