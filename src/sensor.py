def classify_humidity(humidity):
    if humidity >= 70:
        return "HIGH"
    elif humidity >= 50:
        return "WARNING"
    else:
        return "NORMAL"

def create_reading(temperature, humidity):
    status = classify_humidity(humidity)

    reading = {
        "temp": temperature,
        "hum": humidity,
        "status": status
    }

    return reading

def count_values(data):
    if isinstance(data, dict):
        total = 0
        for value in data.values():
            total += count_values(value)
        return total

    elif isinstance(data, list):
        total = 0
        for item in data:
            total += count_values(item)
        return total

    else:
        return 1
