def sjf_scheduler(ready_queue):
    """
    Shortest Job First (Non-preemptive)
    """
    if not ready_queue:
        return None
    return min(ready_queue, key=lambda task: task.remaining_time)
