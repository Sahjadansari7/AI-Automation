import csv
import os


def export_tasks_to_csv(tasks, filename):
    os.makedirs("exports", exist_ok=True)

    file_path = os.path.join("exports", filename)

    if not tasks:
        print(f"No tasks to export: {filename}")
        return

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["userId", "id", "title", "completed"]
        )

        writer.writeheader()
        writer.writerows(tasks)

    print(f"Exported {len(tasks)} tasks to {file_path}")