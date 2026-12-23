import csv
import json

def save_csv(history, filename="sensor_data.csv"):
    if not history:
        print("目前沒有資料可以儲存")
        return

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["temp", "hum", "status", "time"]
            )
            writer.writeheader()
            writer.writerows(history)
        print(f"CSV 已儲存：{filename}")

    except OSError as e:
        print("CSV 儲存失敗：", e)

def save_json(history, filename="sensor_data.json"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(history, file, ensure_ascii=False, indent=4)
        print(f"JSON 已儲存：{filename}")

    except OSError as e:
        print("JSON 儲存失敗：", e)
