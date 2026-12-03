from dataclasses import dataclass
import numpy as np


@dataclass
class GyroscopeInput:
    """
    Входные данные трёхосевого гироскопа.

    Attributes
    ----------
    omega_true : np.ndarray
        Истинная угловая скорость, рад/с.
        Размерность массива: (3,).

    dt : float
        Интервал между измерениями, с.
    """

    omega_true: np.ndarray
    dt: float