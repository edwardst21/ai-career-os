title = "=== AI Career OS ===\n"
print(title)

jobs = []

for _ in range(3):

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
overview = " === Job Overview ===\n"
print(overview)
for job in jobs:
    if job['location'].strip().lower() == "hamburg" :
        print(f"company: {job['company']}")
        
        print(f"position: {job['position']}")
        print(f"location: {job['location']}")   
        print(f"url: {job['url']}")
        print(f"status: {job['status']}")
        print()
        