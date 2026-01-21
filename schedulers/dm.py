def dm_scheduler(ready_queue):
    """
    Deadline Monotonic Scheduling
    Shorter deadline = higher priority
    """
    if not ready_queue:
        return None
    return min(ready_queue, key=lambda task: task.deadline)
