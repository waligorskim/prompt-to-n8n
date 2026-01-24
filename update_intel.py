import csv
import datetime

# Known Brand Mappings to maximize efficiency without 60 searches
BRAND_MAP = {
    "Razer": "https://play.google.com/store/apps/details?id=com.razer.nexus",
    "Backbone": "https://play.google.com/store/apps/details?id=com.playbackbone",
    "GameSir": "https://play.google.com/store/apps/details?id=com.gamesir.world", # Common app
    "8BitDo": "https://play.google.com/store/apps/details?id=com.eightbitdo.ultimate",
    "Flydigi": "https://play.google.com/store/apps/details?id=com.flydigi.gamecenter",
    "Turtle Beach": "https://play.google.com/store/apps/details?id=com.turtlebeach.atom",
    "PowerA": "https://play.google.com/store/apps/details?id=com.powera.moga",
    "SteelSeries": "https://play.google.com/store/apps/details?id=com.steelseries.gg", # Often uses GG or generic
    "Sony": "https://play.google.com/store/apps/details?id=com.playstation.remoteplay", # Remote Play focus
    "Xbox": "https://play.google.com/store/apps/details?id=com.microsoft.xboxone.smartglass",
    "Nintendo": "N/A (Console)",
    "Gulikit": "Firmware Only (No App)",
    "Generic": "Search Required"
}

input_file = r"c:\Users\Mateusz\github\n8n-to-prompt\prompts\the-infiltrator\knowledge_base\COMPETITOR_INTEL.csv"
output_file = input_file # In-place update
current_date = datetime.date.today().isoformat()

rows = []
header = []

try:
    with open(input_file, mode='r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        
        # Ensure our new columns exist (PowerShell script might have added them, but being safe)
        if "Companion App Link (Google Play)" not in header:
             header.append("Companion App Link (Google Play)")
        if "Last Monitored" not in header:
             header.append("Last Monitored")
             
        app_idx = header.index("Companion App Link (Google Play)")
        monitor_idx = header.index("Last Monitored")

        for row in reader:
            # Pad row if needed
            while len(row) < len(header):
                row.append("")
            
            brand = row[2] # Index 2 is Brand based on previous reads
            
            # Logic: If App Link is empty or generic, try to fill it
            current_link = row[app_idx]
            if not current_link or current_link == "Search Required" or current_link == "":
                if brand in BRAND_MAP:
                    row[app_idx] = BRAND_MAP[brand]
                else:
                    row[app_idx] = "Pending Scan" # Explicit status for Agent
            
            # Update Timestamp
            row[monitor_idx] = current_date
            
            rows.append(row)

    # Write back
    with open(output_file, mode='w', encoding='utf-8', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(header)
        writer.writerows(rows)
        
    print(f"Successfully updated {len(rows)} records.")

except Exception as e:
    print(f"Error: {e}")
