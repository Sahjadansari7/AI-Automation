import requests
import csv

url = "https://jsonplaceholder.typicode.com/todos"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()


    # incompleted task
    incompleted_task = []

    for task in data :
        if not task ["completed"] == True:
            incompleted_task.append(task)

    # # Export completed tasks to CSV
    # completed_tasks = []

    # for task in data:
    #     if task["completed"] == True:
    #         completed_tasks.append(task)

    with open("API-Automation/incompleted_tasks.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["userId", "id", "title", "completed"]
        )

        writer.writeheader()
        writer.writerows(incompleted_task)

    print("Incompleted tasks exported successfully!")
    print("Total incomplete tasks:", len(incompleted_task))

except requests.exceptions.RequestException as error:
    print("API Error:", error) 



    # //for completed task//
    # for task in data:
    #     if task["completed"] == True:
    #         print("Task ID:", task["id"])
    #         print("Title:", task["title"])
    #         print("--------------------")

    # //incomplete task check//
    # completed_count = 0

    # for task in data:
    #     if task["completed"]:
    #         completed_count += 1

    # print("Total completed tasks:", completed_count)

    # // //incomplete task check//

    # incomplete_count = 0

#     for task in data:
#         if not task["completed"]:
#             incomplete_count += 1

#     print("Total incomplete tasks:", incomplete_count)
# except requests.exceptions.RequestException as error:
#         print("API Error:", error)

