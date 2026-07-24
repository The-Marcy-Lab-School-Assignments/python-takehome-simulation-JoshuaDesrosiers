# NYC 311 Service Requests Analysis
 
## How to Run
 
1. Make sure you have Python 3 installed.
2. Navigate to this folder in your terminal.
3. Run the script:
 
python3 analysis.py
 
Output will be saved to `output.txt`. The console will confirm when the file has been written.
 
## What This Script Does
 
This script reads NYC 311 service requests from `nyc_311_requests.csv` and generates a report on the data. It counts how many requests are open, finds the most common complaint type, and breaks down request totals, complaint types, and closure rates by borough. The results are written to `output.txt` in a specific formatted order.
 
## Dependencies
 
This script uses only Python's built-in libraries: `csv`, `os`, and `collections` (`defaultdict`).
 
## Notes
 
Closure rates are rounded to one decimal place. When boroughs are tied for the top 3 by total requests, they are listed alphabetically.