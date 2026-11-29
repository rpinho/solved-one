"""Read both child pipes within a shared time and byte budget (POSIX)."""
import os
import selectors
import subprocess
from time import monotonic


class OutputLimit(ValueError):
    pass


def bounded_output(process, timeout, limit=4 * 1024**2, *, first_stdout=None):
    deadline = monotonic() + timeout
    buffers = [bytearray(), bytearray()]
    remaining = limit
    with selectors.DefaultSelector() as pipes:
        pipes.register(process.stdout, selectors.EVENT_READ, buffers[0])
        pipes.register(process.stderr, selectors.EVENT_READ, buffers[1])
        while pipes.get_map():
            left = deadline - monotonic()
            if left <= 0:
                raise subprocess.TimeoutExpired(process.args, timeout)
            for key, _ in pipes.select(left):
                chunk = os.read(key.fd, min(65536, remaining + 1))
                if not chunk:
                    pipes.unregister(key.fd)
                    continue
                remaining -= len(chunk)
                if remaining < 0:
                    raise OutputLimit(f"verifier output exceeds {limit} bytes")
                if first_stdout is not None and key.data is buffers[0]:
                    first_stdout(chunk)
                    first_stdout = None
                    continue
                key.data.extend(chunk)
    process.wait(timeout=max(0, deadline - monotonic()))
    # An already-exited child can pass wait(timeout=0) after the deadline.
    if monotonic() >= deadline:
        raise subprocess.TimeoutExpired(process.args, timeout)
    return bytes(buffers[0]), bytes(buffers[1])
