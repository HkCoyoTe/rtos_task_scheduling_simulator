from core.task import Task
from core.kernel import RTOSKernel
from schedulers.round_robin import round_robin_scheduler
from analysis.metrics import cpu_utilization
from schedulers.round_robin import round_robin_scheduler
from visualization.gantt import plot_gantt

# Define tasks
tasks = [
    Task(task_id="T1", arrival_time=0, execution_time=5),
    Task(task_id="T2", arrival_time=2, execution_time=3),
    Task(task_id="T3", arrival_time=4, execution_time=2),
]

# Initialize kernel
kernel = RTOSKernel(
    tasks=tasks,
    scheduler=round_robin_scheduler,
    time_limit=10
)

kernel.run()

print("\nScheduling Timeline:")
for t in kernel.timeline:
    print(t)
print("\nDeadline Misses:", kernel.deadline_misses)
print("CPU Utilization:", cpu_utilization(kernel.time_limit, kernel.cpu_idle_time), "%")
plot_gantt(kernel.timeline, title="Round Robin Scheduling Gantt Chart")