import pandas as pd, random, datetime
random.seed(42)
depts = {"Sales":15, "Operations":15, "Finance":10, "Customer Service":10}
dates = []
d = datetime.date(2026,11,2)
while len(dates) < 30:
    if d.weekday() < 5:
        dates.append(d)
    d += datetime.timedelta(days=1)

rows = []
for date in dates:
    for dept, total in depts.items():
        base = 0.88 if dept != "Operations" else 0.83
        rate = random.uniform(base-0.08, base+0.09)
        present = int(total*rate)
        rows.append({"date": date.isoformat(), "department": dept, "present": present, "absent": total-present, "total_staff": total})

df = pd.DataFrame(rows)
df.to_csv("hr_attendance.csv", index=False)
print("DONE - rows:", len(df))