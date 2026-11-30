import json
import os
import sys

def display_menu():
    print("1. Add a job")
    print("2. Display all jobs")
    print("3. Filter jobs by location")
    print("4. Exit")
def load_jobs():
    try:
        with open("jobs.json", "r") as f:
            jobs = json.load(f)
    except FileNotFoundError: 
        jobs = []
    except json.JSONDecodeError as e: 
        print("Invalid JSON syntax:", e)
        sys.exit(1)
    except PermissionError: 
        print("You don't have the necessary permissions.")
        sys.exit(1)
    return jobs

def add_job(jobs):
            company = input("company: ")
            position = input("position: ")
            location = input("location: ")
            url = input("url: ")
            job = {
            "company" :company,
            "position" : position,
            "location" : location,
            "url" : url,
            "status" : "open"
            }
            jobs.append(job)

def validate_jobs(jobs):
    if not isinstance(jobs, list):
        print("Error: Expected a list")
        sys.exit(1)

    required_keys = ["company","position","location","url","status"]
    for job in jobs:
        if not isinstance(job, dict):
            print("Error: Expected a job dictionary.")
            sys.exit(1)
        for key in required_keys:
            if key not in job:
                print(f"Error: Missing required key '{key}'.")
                sys.exit(1)
            if not isinstance(job[key], str):
                print(f"Error: Field '{key}' must be a string.")
                sys.exit(1)

def save_jobs(jobs):
            try:
                with open("jobs.tmp", "w") as f:
                    json.dump(jobs, f, indent=4)
                os.replace("jobs.tmp", "jobs.json")
            except OSError as err:
                print(f"Error: Unable to save jobs.json: {err}")
                sys.exit(1)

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
                print(f"company: {job['company']}")
                print(f"position: {job['position']}")
                print(f"location: {job['location']}")   
                print(f"url: {job['url']}")
                print(f"status: {job['status']}")
                print()

        #display matching jobs
        if matching_jobs == 0:
            print(f"No jobs found in {location_input}")
        else:
            print(f"There are {matching_jobs} jobs registered in {location_input}")


def main():
    title = "=== AI Career OS ===\n"
    print(title)
    jobs = load_jobs()
    validate_jobs(jobs)
    
    while True:
        display_menu()
        user_input = input("Select an option: ").strip()
        if user_input == "1":
            add_job(jobs)
            save_jobs(jobs)
            print("Jobs successfully added \n")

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


