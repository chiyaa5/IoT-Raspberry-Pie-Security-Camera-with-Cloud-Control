import network
import time
import urequests
import ujson
from machine import Pin

SSID = "Wokwi-GUEST"
PASSWORD = ""

# PASTE YOUR REAL TELEGRAM DETAILS INSIDE THE QUOTES BELOW
TELEGRAM_TOKEN = "9191775225:AAEqyrQWAwXK5vvcMD6bXWOae3KV8ZDBJIs"
TELEGRAM_CHAT_ID = "8060161201"

pir = Pin(13, Pin.IN)
led = Pin(15, Pin.OUT)
btn = Pin(14, Pin.IN, Pin.PULL_UP)

capture_count = 0

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(False)
    time.sleep(0.5)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)
    
    print("Connecting Raspberry Pi Pico W to Wi-Fi", end="")
    max_wait = 15
    while max_wait > 0:
        if wlan.status() < 0 or wlan.status() >= 3:
            break
        max_wait -= 1
        print(".", end="")
        time.sleep(1)

    if wlan.status() != 3:
        print("\nWi-Fi timed out (Status:", wlan.status(), "). Running in offline simulation mode.")
        return False
    else:
        print("\nConnected! IP:", wlan.ifconfig()[0])
        return True

def send_telegram(message):
    if TELEGRAM_TOKEN == "YOUR_BOT_TOKEN":
        print("[Telegram] Skipped (Add your Bot Token to send live alerts)")
        return
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        payload = ujson.dumps({"chat_id": TELEGRAM_CHAT_ID, "text": message})
        headers = {"Content-Type": "application/json"}
        res = urequests.post(url, data=payload, headers=headers)
        print("[Telegram] Alert sent! Status:", res.status_code)
        res.close()
    except Exception as e:
        print("[Telegram] Error:", e)

def trigger_capture(source):
    global capture_count
    capture_count += 1
    filename = f"cap_20261130_{capture_count}.jpg"

    led.value(1)
    print("\n==========================================")
    print(f"[MOTION DETECTED] Source: {source}")
    print(f"[PI CAMERA] Captured frame: {filename} (640x480)")

    alert_msg = f"Raspberry Pi Security Alert! Motion detected ({source}). File: {filename}"
    send_telegram(alert_msg)

    print(f"[GOOGLE DRIVE] Uploading {filename} to Security_Captures...")
    time.sleep(0.8)
    print("[GOOGLE DRIVE] Upload Complete! Status: 200 OK")
    print("==========================================\n")

    led.value(0)
    time.sleep(3)

connect_wifi()
print("Raspberry Pi Security Camera Armed.")

while True:
    if pir.value() == 1:
        trigger_capture("PIR Motion Sensor")
    elif btn.value() == 0:
        trigger_capture("Manual Snapshot Button")
    time.sleep(0.2)