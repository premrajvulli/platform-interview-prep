"""Time is an input, so a test can check the expiry instant without waiting."""


def is_active(now, expires_at=None):
    return expires_at is None or now < expires_at


if __name__ == "__main__":
    for now in (59, 60, 61):
        print(now, is_active(now, expires_at=60))
