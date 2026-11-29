import json
import os
import sys

title = "=== AI Career OS ===\n"
print(title)

#Load existing jobs
try:
    with open("jobs.json", "r") as f:
        jobs = json.load(f)
except FileNotFoundError: #handles if files doesnt exist
    jobs = []
except json.JSONDecodeError as e: #handles if file contains invalid json
    print("Invalid JSON syntax:", e)
    sys.exit(1)
except PermissionError: #handles if file cant be accessed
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
for _ in range(1):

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

overview = " === Job Overview ===\n"
print(overview)
matching_jobs = 0


#display matching jobs
for job in jobs:
    if job['location'].strip().lower() == "hamburg" :
        matching_jobs += 1
        print(f"company: {job['company']}")
        
        print(f"position: {job['position']}")
        print(f"location: {job['location']}")   
        print(f"url: {job['url']}")
        print(f"status: {job['status']}")
        print()

if matching_jobs == 0:
        print("No jobs found in Hamburg")
else:
        print(f"There are {matching_jobs} jobs registered in Hamburg")
