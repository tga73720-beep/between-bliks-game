"""Таймер моргания со случайным интервалом."""
import random
import config


class BlinkTimer:
    def __init__(self, min_s=None, max_s=None):
        self.min_s = min_s if min_s is not None else config.BLINK_MIN_S
        self.max_s = max_s if max_s is not None else config.BLINK_MAX_S
        self._target = 0.0
        self._elapsed = 0.0
        self._reset()

    def _reset(self):
        # защита от деления на ноль и перепутанных границ
        lo = max(0.1, float(self.min_s))
        hi = max(lo + 0.1, float(self.max_s))
        self._target = random.uniform(lo, hi)
        self._elapsed = 0.0

    def update(self, dt):
        """Возвращает True, если моргание сработало."""
        self._elapsed += dt
        if self._elapsed >= self._target:
            self._reset()
            return True
        return False

    def force(self):
        """Отладка: сбросить таймер и вернуть True."""
        self._reset()
        return True

    def progress(self):
        if self._target <= 0:
            return 0.0
        return min(1.0, self._elapsed / self._target)  
