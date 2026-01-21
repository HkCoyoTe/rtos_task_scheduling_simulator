import matplotlib.pyplot as plt

def plot_gantt(timeline, title="RTOS Scheduling Gantt Chart"):
    times = []
    tasks = []

    for time, task in timeline:
        times.append(time)
        tasks.append(task)

    unique_tasks = list(set(tasks))
    task_map = {task: i for i, task in enumerate(unique_tasks)}

    y = [task_map[task] for task in tasks]

    plt.figure(figsize=(12, 4))
    plt.bar(times, [1]*len(times), bottom=y)

    plt.yticks(range(len(unique_tasks)), unique_tasks)
    plt.xlabel("Time")
    plt.ylabel("Task")
    plt.title(title)
    plt.grid(True)
    plt.show()
