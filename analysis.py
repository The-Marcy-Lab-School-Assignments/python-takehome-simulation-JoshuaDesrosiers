from collections import defaultdict
import csv, os

rows = []
with open(os.path.abspath('nyc_311_requests.csv')) as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

request_counts = defaultdict(int)
borough_counts = defaultdict(int)
borough_open_counts = defaultdict(int)
borough_closed_counts = defaultdict(int)
open_requests = 0

for row in rows:
    borough = row['borough']
    complaint_type = row['complaint_type']
    status = row['resolution_status']

    request_counts[complaint_type] += 1
    borough_counts[borough] += 1

    if status == 'Open':
        open_requests += 1
        borough_open_counts[borough] += 1
    else:
        borough_closed_counts[borough] += 1

# Question 2: most common complaint type
largest_request = max(request_counts, key=request_counts.get)

# Question 4: complaint types sorted by count, highest to lowest
sorted_complaint_counts = sorted(request_counts.items(), key=lambda item: item[1], reverse=True)

# Question 5: borough with the most open requests
borough_most_open = max(borough_open_counts, key=borough_open_counts.get)

# Question 6: closure rate (percentage closed) for each borough
closure_rates = {}
for borough, total in borough_counts.items():
    closed = borough_closed_counts[borough]
    closure_rates[borough] = round((closed / total) * 100, 1)

# Question 7: top 3 boroughs by total requests, ties broken alphabetically
top_boroughs = sorted(borough_counts.items(), key=lambda item: (-item[1], item[0]))[:3]

with open('output.txt', 'w') as f:
    f.write(f"Open requests: {open_requests}\n")
    f.write(f"\nMost common complaint type: {largest_request} ({request_counts[largest_request]} requests)\n")
    f.write("\nRequests per borough:")
    for borough, count in sorted(borough_counts.items()):
        f.write(f"\n- {borough}: {count}")

    f.write("\n\nRequests by complaint type:")
    for complaint_type, count in sorted_complaint_counts:
        f.write(f"\n- {complaint_type}: {count}")

    f.write(f"\n\nBorough with most open requests: {borough_most_open} ({borough_open_counts[borough_most_open]} open)\n")

    f.write("\nClosure rate by borough:")
    for borough, rate in sorted(closure_rates.items()):
        f.write(f"\n- {borough}: {rate}%")

    f.write("\n\nTop 3 boroughs by total requests:")
    for i, (borough, count) in enumerate(top_boroughs, start=1):
        f.write(f"\n{i}. {borough} ({count} requests)")
    f.write("\n")

print("Output saved to output.txt")
