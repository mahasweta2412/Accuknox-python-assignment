from collections import Counter

LOG_FILE = "access.log"

def analyze_logs():
    with open(LOG_FILE, "r") as file:
        logs = file.readlines()

    ip_list = []
    pages = []
    error_404 = 0

    for line in logs:
        parts = line.split()
        ip_list.append(parts[0])
        pages.append(parts[6])

        if "404" in line:
            error_404 += 1

    print("Total 404 Errors:", error_404)
    print("Top IP Addresses:", Counter(ip_list).most_common(5))
    print("Most Requested Pages:", Counter(pages).most_common(5))

analyze_logs()