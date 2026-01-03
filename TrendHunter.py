# B:\pyProjects\HighDemandProducts\TrendHunter\TrendHunter.py

from pytrends.request import TrendReq
import pandas as pd
import os


# --- FUNCTION TO HANDLE FILE VERSIONING ---
def get_unique_filename(base_name="trend_report.txt"):
    if not os.path.exists(base_name):
        return base_name
    
    counter = 1
    filename, extension = os.path.splitext(base_name)
    while True:
        new_name = f"{filename}_v{counter}{extension}"
        if not os.path.exists(new_name):
            return new_name
        counter += 1

# --- MAIN SCRIPT ---
pytrends = TrendReq(hl='en-US', tz=360)

# Define BROAD industries you are interested in
# Don't put specific product names. Put categories.
industries = ["Artificial Intelligence", "SaaS", "Automation", "Remote Work"]

pytrends.build_payload(industries, geo='US') # Change geo to 'KE' for Kenya if needed

# Get Related Queries
related_queries = pytrends.related_queries()


# Prepare the output string
output_text = []
output_text.append("--- RISING TRENDS REPORT ---")
print("--- RISING TRENDS (POSSIBLE PRODUCT IDEAS) ---")

for industry in industries:
    header = f"\nChecking Industry: {industry}"
    print(header)
    output_text.append(header)
    
    # "rising" returns queries that have grown significantly recently
    # This is where "Breakout" trends live
    try:
        rising_data = related_queries[industry]['rising']
        
        if rising_data is not None:
            # Show top 10 rising queries
            top_10 = rising_data.head(10)
            print(top_10)
            # Convert dataframe to string for the file
            output_text.append(top_10.to_string())

        else:
            msg = "No rising data found."
            print(msg)
            output_text.append(msg)
            
    except KeyError:
        msg = "Not enough data."
        print(msg)
        output_text.append(msg)
        
# --- SAVE TO FILE ---
filename = get_unique_filename("trend_results.txt")
with open(filename, "w", encoding="utf-8") as f:
    f.write("\n".join(output_text))

print(f"\n[SUCCESS] Results saved to: {filename}")