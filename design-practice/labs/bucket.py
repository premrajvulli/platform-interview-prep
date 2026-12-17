"""Single-process token bucket. Calls must be serialized, with monotonic time."""
from dataclasses import dataclass, field


@dataclass
class Bucket:
    capacity: int
    per_second: float
    last: float = 0
    tokens: float = field(init=False)

    def __post_init__(self):
        if self.capacity < 1 or self.per_second < 0:
            raise ValueError("capacity must be positive and refill nonnegative")
        self.tokens = self.capacity

    def allow(self, now):
        if now < self.last:
            raise ValueError("time went backwards")
        gained = (now - self.last) * self.per_second
        self.tokens = min(self.capacity, self.tokens + gained)
        self.last = now
        if self.tokens < 1:
            return False
        self.tokens -= 1
        return True


if __name__ == "__main__":
    bucket = Bucket(3, 1)
    for t in (0, 0, 0, 0, 2, 2):
        print(t, bucket.allow(t), bucket.tokens)
