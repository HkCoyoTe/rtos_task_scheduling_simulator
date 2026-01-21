from collections import deque

def round_robin_scheduler(ready_queue, time_quantum=2):
    """
    Round Robin Scheduler (handled inside kernel)
    """
    if not ready_queue:
        return None
    return ready_queue[0]
