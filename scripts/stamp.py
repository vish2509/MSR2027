import json, datetime
p = "data.json"
d = json.load(open(p, encoding="utf-8"))
d["updated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("stamped", d["updated_at"])
