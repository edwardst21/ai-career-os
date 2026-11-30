import json
import os
import sys
from urllib.parse import urlparse
ALLOWED_STATUSES = {
    "open",
    "applied",
    "interview",
    "accepted",
    "rejected",
    "closed"
}
class JobValidationError(ValueError):
    pass
class StorageError(Exception):
    pass

def display_menu():
    print("1. Add a job")
    print("2. Display all jobs")
    print("3. Filter jobs by location")
    print("4. Exit")
def load_jobs():
    try:
        with open("jobs.json", "r",encoding="utf-8") as f:
            jobs = json.load(f)
    except FileNotFoundError: 
        jobs = []
    except json.JSONDecodeError as err: 
        raise StorageError(f"Invalid JSON syntax: {err}") from err
    except UnicodeDecodeError as err:
            raise StorageError(f"Invalid file encoding: {err}") from err
    except PermissionError: 
        raise StorageError(f"You don't have the necessary permissions: {err}") from err 
    except OSError as err:
         raise StorageError(f"Unable to load jobs.json: {err}")from err
    return jobs

def add_job(jobs):
            company = input("company: ").strip()
            position = input("position: ").strip()
            location = input("location: ").strip()
            url = input("url: ").strip()
            job = {
            "company" :company,
            "position" : position,
            "location" : location,
            "url" : url,
            "status" : "open"
            }
            validate_job(job)
            if is_duplicate_job(jobs,url):
                raise JobValidationError("Job already exists.")
            jobs.append(job)

def is_duplicate_job(jobs, url):
     url = url.strip()
     for job in jobs:
          if job["url"].strip() == url:
               return True
     return False
def is_valid_url(url):

     try:
        parsed = urlparse(url)
        if parsed.scheme not in ("https","http"): #checks protocol or url scheme
            return False
        if not parsed.hostname: #checks hostname parameters
            return False
        return True
     except ValueError:
        return False
     
def is_valid_status(status):
     if status not in ALLOWED_STATUSES:
          return False
     return True

def validate_job(job):
        if not isinstance(job, dict):
            raise JobValidationError("Expected a job dictionary.")
        required_keys = ["company","position","location","url","status"]
        for key in required_keys:
            if key not in job:
                raise JobValidationError(f"Missing required key '{key}'.")
            if not isinstance(job[key], str):
                raise JobValidationError(f"Error: Field '{key}' must be a string.")
            if not job[key].strip():
                raise JobValidationError(f"Error: Field '{key}' must not be empty.")
        if not is_valid_url(job["url"]):
                     raise JobValidationError("Invalid URL.")
        if not is_valid_status(job["status"]):
                     raise JobValidationError("Invalid status.")
                 
     
def validate_jobs(jobs):
    if not isinstance(jobs, list):
        raise JobValidationError("Expected a list.")
    for job in jobs:
         validate_job(job)


def save_jobs(jobs):
            try:
                with open("jobs.tmp", "w") as f:
                    json.dump(jobs, f, indent=4)
                os.replace("jobs.tmp", "jobs.json")
            except OSError as err:
                raise StorageError(f"Error: Unable to save jobs.json: {err}") from err

def display_job(job):
            print(f"company: {job['company']}")
            print(f"position: {job['position']}")
            print(f"location: {job['location']}")   
            print(f"url: {job['url']}")
            print(f"status: {job['status']}")
            print()

def display_all_jobs(jobs):
        print(" === Job Overview ===\n")

        for job in jobs:
             display_job(job)
        print(f"There are {len(jobs)} jobs registered \n")
     
def filter_jobs(jobs):
        location_input = input("Enter location: ").strip().lower()
        print(" === Matching Jobs ===\n")
        matching_jobs = 0
        for job in jobs:
            if job['location'].strip().lower() == location_input :
                matching_jobs += 1
                display_job(job)

        #display matching jobs
        if matching_jobs == 0:
            print(f"No jobs found in {location_input}")
        else:
            print(f"There are {matching_jobs} jobs registered in {location_input}")


def main():
    title = "=== AI Career OS ===\n"
    print(title)

    try: 
        jobs = load_jobs()
        validate_jobs(jobs)
    except JobValidationError as err:
         print(f"Validation failed: {err}")
         sys.exit(1)
    except StorageError as err:
        print(f"Storage failed: Unable to loads jobs.json: {err}")
        sys.exit(1)
    while True:
        display_menu()
        user_input = input("Select an option: ").strip()
        if user_input == "1":
            try:
                new_jobs = jobs.copy()
                add_job(new_jobs)
                save_jobs(new_jobs)
                jobs = new_jobs
                print("Jobs successfully added \n")
            except JobValidationError as err:
                print(f"Validation failed: {err}")
            except StorageError as err:
                print(f"Storage failed: {err}")
        elif user_input == "2":
             display_all_jobs(jobs)
        elif user_input == "3":
             filter_jobs(jobs)
        elif user_input == "4":
            print("Exiting AI-Career-OS")
            break
        else:
            print("Invalid option. Please try again.")
        
if __name__ == "__main__":
    main()


