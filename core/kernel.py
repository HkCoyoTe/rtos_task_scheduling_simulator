class RTOSKernel:
    def __init__(self, tasks, scheduler, time_limit=50, time_quantum=2):
        self.tasks = tasks
        self.scheduler = scheduler
        self.time_limit = time_limit
        self.time_quantum = time_quantum

        self.time = 0
        self.ready_queue = []
        self.running_task = None
        self.quantum_counter = 0

        self.timeline = []
        self.cpu_idle_time = 0
        self.deadline_misses = []

    def admit_tasks(self):
        for task in self.tasks:
            if task.arrival_time == self.time and task.state == "NEW":
                task.state = "READY"
                self.ready_queue.append(task)

    def check_deadlines(self):
        for task in self.ready_queue:
            if task.deadline is not None and self.time > task.deadline:
                if task.task_id not in self.deadline_misses:
                    self.deadline_misses.append(task.task_id)

    def run(self):
        print("Starting RTOS Simulation...\n")

        while self.time < self.time_limit:
            self.admit_tasks()
            self.check_deadlines()

            selected_task = self.scheduler(self.ready_queue)

            if selected_task:
                if self.running_task != selected_task:
                    self.quantum_counter = 0

                self.running_task = selected_task
                selected_task.state = "RUNNING"

                selected_task.remaining_time -= 1
                self.quantum_counter += 1
                self.timeline.append((self.time, selected_task.task_id))

                # Task completed
                if selected_task.remaining_time == 0:
                    selected_task.state = "COMPLETED"
                    self.ready_queue.remove(selected_task)
                    self.running_task = None
                    self.quantum_counter = 0

                # Round Robin quantum expiry
                elif self.quantum_counter >= self.time_quantum:
                    selected_task.state = "READY"
                    self.ready_queue.remove(selected_task)
                    self.ready_queue.append(selected_task)
                    self.running_task = None
                    self.quantum_counter = 0
                else:
                    selected_task.state = "READY"

            else:
                self.timeline.append((self.time, "IDLE"))
                self.cpu_idle_time += 1

            self.time += 1

        print("Simulation finished.")
