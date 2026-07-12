def print_failed_job(job, root_cause):
    print(">> Failed job found.")
    print("Job ID:", job.get("job_id"))
    print("Scenario:", job.get("scenario"))
    print("Error message:", job.get("error_message"))
    print("Probable root cause:", root_cause)
    print()

def print_db_summary(
        failed_jobs_in_db,
        passed_jobs_in_db,
        root_cause_counts):
    print("Failed jobs in database:", failed_jobs_in_db)
    print("Passed jobs in database:", passed_jobs_in_db)
    print("Root causes in database:")
    for root_cause in root_cause_counts:
        print("  " + root_cause[0] + ":", root_cause[1])
    print()

def print_saved_jobs(saved_jobs):
    print(">> Jobs saved in database:")
    for saved_jobs in saved_jobs:
        print(saved_jobs)

def print_simulation_summary(total_jobs, passed_jobs, failed_jobs):
    print(">> Simulation summary")
    print("Total jobs:", total_jobs)
    print("Passed jobs:", passed_jobs)
    print("Failed jobs:", failed_jobs)