import json
from analyzer import classify_error
from report import print_failed_job, print_saved_jobs, print_db_summary, print_simulation_summary
from database import (
    connect_database,
    create_table,
    insert_job,
    get_all_jobs,
    count_failed_jobs,
    count_passed_jobs,
    get_root_cause_counts)

print()
print(">> ADAS Simulation Job Monitor")
print(">> Program started successfully..")

with open("simulation_jobs.json", "r", encoding="utf-8") as file:
    simulation_jobs = json.load(file)

connection = connect_database()
create_table(connection)
print(">> Database connected successfully.")
print()

total_jobs = len(simulation_jobs)
passed_jobs = 0
failed_jobs = 0

for job in simulation_jobs:
    if job.get("status") == "passed":
        passed_jobs += 1
        root_cause = "No issue"

    elif job.get("status") == "failed":
        failed_jobs += 1

        root_cause = classify_error(job.get("error_message"))
        print_failed_job(job, root_cause)

    insert_job(connection, job, root_cause)

saved_jobs = get_all_jobs(connection)
print_saved_jobs(saved_jobs)
print()

failed_jobs_in_db = count_failed_jobs(connection)
passed_jobs_in_db = count_passed_jobs(connection)
root_cause_counts = get_root_cause_counts(connection)

print_db_summary(failed_jobs_in_db, passed_jobs_in_db, root_cause_counts)
print()
print_simulation_summary(total_jobs, failed_jobs, passed_jobs)