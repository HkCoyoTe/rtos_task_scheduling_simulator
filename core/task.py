class Task:
    def __init__(self, task_id, arrival_time, execution_time,
                 deadline=None, period=None, priority=0):
        self.task_id = task_id
        self.arrival_time = arrival_time
        self.execution_time = execution_time
        self.remaining_time = execution_time

        self.deadline = deadline
        self.period = period
        self.priority = priority

        self.state = "NEW"  # NEW, READY, RUNNING, COMPLETED

    def __repr__(self):
        return (f"Task({self.task_id}, AT={self.arrival_time}, "
                f"RT={self.remaining_time}, DL={self.deadline}, "
                f"PR={self.priority}, STATE={self.state})")
