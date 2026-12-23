import json
import time
import paho.mqtt.client as mqtt

from sensor import create_reading
from storage import save_csv, save_json
from config import MQTT_USER, MQTT_PASS

MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883
MQTT_TOPIC = "D1515375/aita/esp32/dht11"

history = []

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("MQTT 連線成功")
        client.subscribe(MQTT_TOPIC)
    else:
        print("連線失敗：", reason_code)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        reading = create_reading(
            float(data["temp"]),
            float(data["hum"])
        )

        reading["time"] = time.strftime("%Y-%m-%d %H:%M:%S")
        history.append(reading)

        print(f"溫度：{reading['temp']:.1f} °C")
        print(f"濕度：{reading['hum']:.1f} %")
        print(f"狀態：{reading['status']}")

    except (ValueError, KeyError, TypeError):
        print("資料格式錯誤")

def main():
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        protocol=mqtt.MQTTv311
    )

    client.username_pw_set(MQTT_USER, MQTT_PASS)
    client.on_connect = on_connect
    client.on_message = on_message

    try:
        print("正在連接 MQTT...")
        client.connect(MQTT_BROKER, MQTT_PORT, 60)

        choice = input("是否開始接收感測資料？(y/n)：")

        if choice == "y":
            client.loop_forever()
        else:
            print("結束程式")
    except OSError as e:
        print("MQTT 連線錯誤：", e)
    except KeyboardInterrupt:
        print("程式結束")

    finally:
        client.disconnect()
        save_csv(history)
        save_json(history)

if __name__ == "__main__":
    main()
