print("🚀 Starting Full Data Extraction Pipeline...")
import os
import json
import pandas as pd

base_path = r"C:\Users\Supriya.Jadhav\Music\Project Files\Phone Pay\data\phonepe-pulse"
# ---------------------------
# 1. AGGREGATED TRANSACTION
# ---------------------------
agg_path = os.path.join(base_path, "aggregated", "transaction", "country", "india", "state")

print("Checking path:", agg_path)

if not os.path.exists(agg_path):
    print("❌ PATH NOT FOUND")
else:
    print("✅ PATH FOUND")
    print("States:", os.listdir(agg_path)[:5])
agg_list = []

for state in os.listdir(agg_path):
    for year in os.listdir(os.path.join(agg_path, state)):
        for file in os.listdir(os.path.join(agg_path, state, year)):
            file_path = os.path.join(agg_path, state, year, file)

            with open(file_path, "r") as f:
                data = json.load(f)

                try:
                    for item in data["data"]["transactionData"]:
                        for p in item["paymentInstruments"]:
                            agg_list.append({
                                "state": state,
                                "year": int(year),
                                "quarter": int(file.split(".")[0]),
                                "category": item["name"],
                                "count": p["count"],
                                "amount": p["amount"]
                            })
                except:
                    pass

agg_df = pd.DataFrame(agg_list)
agg_df.to_csv("aggregated_transaction.csv", index=False)

# ---------------------------
# 2. MAP DATA (DISTRICT)
# ---------------------------
map_path = os.path.join(base_path, "map", "transaction", "hover", "country", "india", "state")

map_list = []

for state in os.listdir(map_path):
    for year in os.listdir(os.path.join(map_path, state)):
        for file in os.listdir(os.path.join(map_path, state, year)):

            file_path = os.path.join(map_path, state, year, file)

            with open(file_path, "r") as f:
                data = json.load(f)

                try:
                    for d in data["data"]["hoverDataList"]:
                        map_list.append({
                            "state": state,
                            "year": int(year),
                            "quarter": int(file.split(".")[0]),
                            "district": d["name"],
                            "count": d["metric"][0]["count"],
                            "amount": d["metric"][0]["amount"]
                        })
                except:
                    pass

map_df = pd.DataFrame(map_list)
map_df.to_csv("map_transaction.csv", index=False)

# ---------------------------
# 3. TOP DATA (PINCODE)
# ---------------------------
top_path = os.path.join(base_path, "top", "transaction", "country", "india", "state")

top_list = []

for state in os.listdir(top_path):
    for year in os.listdir(os.path.join(top_path, state)):
        for file in os.listdir(os.path.join(top_path, state, year)):

            file_path = os.path.join(top_path, state, year, file)

            with open(file_path, "r") as f:
                data = json.load(f)

                try:
                    for p in data["data"]["pincodes"]:
                        top_list.append({
                            "state": state,
                            "year": int(year),
                            "quarter": int(file.split(".")[0]),
                            "pincode": p["entityName"],
                            "count": p["metric"]["count"],
                            "amount": p["metric"]["amount"]
                        })
                except:
                    pass

top_df = pd.DataFrame(top_list)
top_df.to_csv("top_pincode.csv", index=False)

# ---------------------------
# 4. INSURANCE DATA
# ---------------------------
ins_path = os.path.join(base_path, "aggregated", "insurance", "country", "india", "state")
ins_list = []

for state in os.listdir(ins_path):
    for year in os.listdir(os.path.join(ins_path, state)):
        for file in os.listdir(os.path.join(ins_path, state, year)):

            file_path = os.path.join(ins_path, state, year, file)

            with open(file_path, "r") as f:
                data = json.load(f)

                try:
                    ins_list.append({
                        "state": state,
                        "year": int(year),
                        "quarter": int(file.split(".")[0]),
                        "count": data["data"]["aggregated"]["count"],
                        "amount": data["data"]["aggregated"]["amount"]
                    })
                except Exception as e:
                 print("Skipped file:", file_path)

ins_df = pd.DataFrame(ins_list)
ins_df.to_csv("insurance.csv", index=False)

print("✅ ALL DATA EXTRACTED SUCCESSFULLY")
print("\n📊 EXTRACTION SUMMARY")
print("Aggregated rows:", len(agg_df))
print("District rows:", len(map_df))
print("Pincode rows:", len(top_df))
print("Insurance rows:", len(ins_df))