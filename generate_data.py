
import pandas as pd
import random
from datetime import date, timedelta

random.seed(42)

channels = ["Google", "Instagram", "Facebook", "YouTube", "Email"]

data = []

for i in range(1, 81):
    start_date = date(2026, 1, 1) + timedelta(days=random.randint(0, 330))
    impressions = random.randint(1000, 50000)
    clicks = random.randint(0, min(5000, impressions))
    conversions = random.randint(0, clicks) if clicks > 0 else 0
    spend = round(random.uniform(500, 20000), 2)

    data.append({
        "campaign_id": f"CAMP{i:03d}",
        "channel": random.choice(channels),
        "start_date": start_date,
        "spend": spend,
        "impressions": impressions,
        "clicks": clicks,
        "conversions": conversions
    })

df = pd.DataFrame(data)

# Add two special test cases
df.loc[0, "clicks"] = 0
df.loc[0, "conversions"] = 0

df.loc[1, "impressions"] = 0
df.loc[1, "clicks"] = 0
df.loc[1, "conversions"] = 0

df.to_csv("data/campaigns.csv", index=False)

print("Successfully created 80 campaign records!")
