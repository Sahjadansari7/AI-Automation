def get_completed_tasks(data):
    completed_tasks = []

    for task in data:
        if task["completed"] == True:
            completed_tasks.append(task)

    return completed_tasks


def get_incomplete_tasks(data):
    incomplete_tasks = []

    for task in data:
        if not task["completed"]:
            incomplete_tasks.append(task)

    return incomplete_tasks