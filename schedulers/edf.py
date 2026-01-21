def edf_scheduler(ready_queue):
    """
    Earliest Deadline First Scheduling
    """
    if not ready_queue:
        return None
    return min(ready_queue, key=lambda task: task.deadline)
