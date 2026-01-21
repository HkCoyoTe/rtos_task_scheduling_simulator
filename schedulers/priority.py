def priority_scheduler(ready_queue):
    """
    Preemptive Priority Scheduling
    Lower number = higher priority
    """
    if not ready_queue:
        return None
    return min(ready_queue, key=lambda task: task.priority)
