def rm_scheduler(ready_queue):
    """
    Rate Monotonic Scheduling
    Shorter period = higher priority
    """
    if not ready_queue:
        return None
    return min(ready_queue, key=lambda task: task.period)
