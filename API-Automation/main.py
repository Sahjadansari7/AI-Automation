from api_client import fetch_tasks
from task_filters import get_completed_tasks, get_incomplete_tasks
from csv_exporter import export_tasks_to_csv


def main():
    data = fetch_tasks()

    if data is None:
        return

    completed_tasks = get_completed_tasks(data)
    incomplete_tasks = get_incomplete_tasks(data)

    export_tasks_to_csv(data, "tasks.csv")
    export_tasks_to_csv(completed_tasks, "completed_tasks.csv")
    export_tasks_to_csv(incomplete_tasks, "incomplete_tasks.csv")


if __name__ == "__main__":
    main()