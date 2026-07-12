import sqlite3

def connect_database():
    connection = sqlite3.connect("simulation_jobs.db")
    return connection

def create_table(connection):
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS simulation_jobs (
            job_id TEXT PRIMARY KEY,
            scenario TEXT,
            vehicle_id TEXT,
            status TEXT,
            duration_seconds INTEGER,
            error_message TEXT,
            root_cause TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()

def insert_job(connection, job, root_cause):
    cursor = connection.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO simulation_jobs (
    job_id,
    scenario,
    vehicle_id,
    status,
    duration_seconds,
    error_message,
    root_cause,
    timestamp
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?) 
""", (
    job.get("job_id"),
    job.get("scenario"),
    job.get("vehicle_id"),
    job.get("status"),
    job.get("duration_seconds"),
    job.get("error_message"),
    root_cause,
    job.get("timestamp")
))
    connection.commit()

def get_all_jobs(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM simulation_jobs")

    jobs = cursor.fetchall()

    return jobs

def count_failed_jobs(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM simulation_jobs
        WHERE status = 'failed'
    """)

    result = cursor.fetchone()

    return result[0]

def count_passed_jobs(connection):
    cursor = connection.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM simulation_jobs
        WHERE status = 'passed'
    """)

    result = cursor.fetchone()
    return result[0]

def get_root_cause_counts(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT root_cause, COUNT(*)
        FROM simulation_jobs
        WHERE status = 'failed'
        GROUP BY root_cause
    """)

    result = cursor.fetchall()

    return result