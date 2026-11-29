import json
import os
import sys

title = "=== AI Career OS ===\n"
print(title)

#Load existing jobs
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
#validate loaded data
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
#collect new job
while True:
    print("1. Add a job")
    print("2. Display all jobs")
    print("3. Filter jobs by location")
    print("4. Exit")
    user_input = input("Select an option: ").strip()
    if user_input == "1":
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

            #save job
            try:
                with open("jobs.tmp", "w") as f:
                    json.dump(jobs, f, indent=4)
                os.replace("jobs.tmp", "jobs.json")
            except OSError as err:
                print(f"Error: Unable to save jobs.json: {err}")
                sys.exit(1)

            print("Jobs successfully added \n")
    elif user_input == "2":
        overview = " === Job Overview ===\n"
        print(overview)
        for job in jobs:
            print(f"company: {job['company']}")
            print(f"position: {job['position']}")
            print(f"location: {job['location']}")   
            print(f"url: {job['url']}")
            print(f"status: {job['status']}")
            print()
        print(f"There are {len(jobs)} jobs registered \n")
    elif user_input == "3":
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
    elif user_input == "4":
        print("4. Exiting AI-Career-OS")
        break
    else:
        print("Invalid option. Please try again.")
    



