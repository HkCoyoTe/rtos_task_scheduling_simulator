def fcfs_scheduler(ready_queue):
    """
    First Come First Serve Scheduling
    """
    if not ready_queue:
        return None
    return ready_queue[0]
