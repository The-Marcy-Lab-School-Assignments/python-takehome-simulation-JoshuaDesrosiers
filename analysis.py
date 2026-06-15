from collections import defaultdict
import csv,os

rows = []
with open(os.path.abspath('nyc_311_requests.csv')) as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)
request_counts = defaultdict(int)
borough_counts = defaultdict(int)
open_requests = 0
for row in rows:
    if row['resolution_status'] == 'Open':
        open_requests += 1
for row in rows:
    request_counts[row['complaint_type']] += 1
    borough_counts[row['borough']] += 1
largest_request = max(request_counts, key=request_counts.get)
with open('output.txt', 'w') as f:
    f.write(f"Open requests: {open_requests}\n")
    f.write(f"\nMost common complaint type: {largest_request} ({request_counts[largest_request]} requests)\n")
    f.write("\nRequests per borough:")
    for borough, count in sorted(borough_counts.items()):
        f.write(f"\n- {borough}: {count}")
