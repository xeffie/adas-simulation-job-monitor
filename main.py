import json

def classify_error(error_message):
    error_message = error_message.lower()

    if "missing" in error_message:
        return "Missing input data"

    elif "timeout" in error_message:
        return "Infrastructure issue"

    elif "out of memory" in error_message:
        return "Resource issue"

    elif "assertion failed" in error_message:
        return "Simulation validation failure"

    elif "invalid configuration" in error_message:
        return "Configuration issue"

    return "Unknown issue"

print(">> ADAS Simulation Job Monitor")
print(">> Program started successfully..")
print()

with open("simulation_jobs.json", "r", encoding="utf-8") as file:
    simulation_jobs = json.load(file)

total_jobs = len(simulation_jobs)
passed_jobs = 0
failed_jobs = 0

for job in simulation_jobs:
    if job["status"] == "passed":
        passed_jobs += 1

    elif job["status"] == "failed":
        failed_jobs += 1

        root_cause = classify_error(job["error_message"])

        print(">> Failed job found.")
        print("Job ID:", job["job_id"])
        print("Scenario:", job["scenario"])
        print("Error message:", job["error_message"])
        print("Probable root cause:", root_cause)
        print()

print(">> Simulation summary")
print("Total jobs:", total_jobs)
print("Passed jobs:", passed_jobs)
print("Failed jobs:", failed_jobs)