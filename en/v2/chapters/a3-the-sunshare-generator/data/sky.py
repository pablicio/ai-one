"""The high-desert sky: sun, rain and each inverter's energy."""
import numpy as np

from world import DAYS, STEPS, day, rng


def year_rain():
    # 1 at the height of the rains (January), 0 at the height of the dry
    doy = np.array([day(d).timetuple().tm_yday
                    for d in range(DAYS)])
    return 0.5 + 0.5 * np.cos(2 * np.pi * (doy - 15) / 365)


def solar_profile():
    # fraction of peak power at each step of each day
    doy = np.array([day(d).timetuple().tm_yday
                    for d in range(DAYS)])[:, None]
    hour = (np.arange(STEPS)[None, :] + 0.5) / 12
    duration = 12 + 0.8 * np.cos(2 * np.pi * (doy - 355) / 365)
    sunrise = 12.25 - duration / 2
    x = np.clip((hour - sunrise) / duration, 0, 1)
    return np.sin(np.pi * x) ** 1.2


RAIN = year_rain()
PROFILE = solar_profile()
DAY_CLOUD = np.clip(
    0.97 - 0.55 * RAIN * rng.beta(2, 2, DAYS), 0.15, 1)


def make_energy(mw, n):
    # kWh of each inverter at each step: days x steps x n
    clarity = np.clip(DAY_CLOUD + rng.normal(0, 0.04, DAYS),
                      0.1, 1)
    shade = 1 - (rng.random((DAYS, STEPS)) ** 4
                 * 0.7 * RAIN[:, None])
    efficiency = rng.normal(1, 0.015, n)
    kw = mw * 1000 / n * 0.82
    e = (PROFILE * clarity[:, None] * shade)[:, :, None]
    e = e * efficiency[None, None, :] * kw * 5 / 60
    down = rng.random((DAYS, n)) < 0.003   # inverter down
    e[np.broadcast_to(down[:, None, :], e.shape)] = 0.0
    return np.round(e, 4)
