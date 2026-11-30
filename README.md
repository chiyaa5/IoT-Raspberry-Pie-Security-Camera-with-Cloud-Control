# IoT Raspberry Pi Security Camera with Cloud Control

A motion-triggered smart security camera system built on Raspberry Pi that detects movement, captures timestamped images, dispatches real-time mobile alerts via a **Telegram Bot**, and automatically archives captured photos to **Google Drive** using the Google Drive API.

---

## Live Simulation & Proof of Work

* **Interactive Wokwi Circuit Simulation:** Open `index.html` (or view via GitHub Pages) to interact with the Raspberry Pi Pico W circuit simulation.
* **Verified Screenshots (`/screenshots`):**
  * `1_wokwi_simulation.png` — Raspberry Pi Pico W motion detection trigger, shutter LED activation, and live Telegram HTTP `200` dispatch log.
  * `2_telegram_alert.png` — Real-time security alert delivered to Telegram mobile/desktop client.
  * `3_drive_upload_cmd.png` — Successful Google Drive API authentication and image upload confirmation.
  * `4_google_drive_folder.png` — Timestamped `.jpg` security capture archived inside the `Security_Captures` Google Drive folder.

---

## System Architecture & Workflow

1. **Motion Detection:**
   * **Hardware Deployment (Raspberry Pi 4):** Continuously compares consecutive grayscale, Gaussian-blurred video frames from the Pi Camera Module v2 using OpenCV (`cv2.absdiff` and `cv2.threshold`).
   * **Wokwi Simulation Prototype (Raspberry Pi Pico W):** Monitors a digital PIR Motion Sensor (`GP13`) and a manual snapshot pushbutton (`GP14`) in MicroPython.
2. **Instant Telegram Notification:** When motion exceeds the configured threshold, the system triggers a background thread / HTTPS POST request to the **Telegram Bot API** (`sendPhoto` / `sendMessage`) to alert the user immediately.
3. **Google Drive Cloud Archiving:** Authenticates with **Google Cloud (Google Drive API v3)** and uploads each timestamped capture (`cap_YYYYMMDD_HHMMSS.jpg`) directly into a dedicated `Security_Captures` cloud folder for remote access and backup.

---

## Components & Hardware Pinout

### 1. Full Raspberry Pi 4 Deployment
| Component | Quantity | Specification / Role |
| :--- | :---: | :--- |
| Raspberry Pi 4 (2GB+) | 1 | Main single-board computer with Wi-Fi |
| Pi Camera Module v2 | 1 | 8MP CSI camera connected via ribbon cable |
| MicroSD Card (32GB) | 1 | Raspberry Pi OS and local buffer storage |
| USB-C Power Supply (5V/3A) | 1 | Regulated power for Pi and camera module |

### 2. Wokwi Simulation Circuit (Raspberry Pi Pico W)
| Component | Module Pin | Pico W Pin | Function |
| :--- | :--- | :--- | :--- |
| PIR Motion Sensor | `VCC` / `GND` / `OUT` | `3V3` / `GND.1` / `GP13` | Detects motion events |
| Manual Capture Button | `Pin 1` / `Pin 2` | `GP14` / `GND.4` | Triggers manual snapshot |
| Shutter Status LED + $220\Omega$ Resistor | `Anode` / `Cathode` | `GP15` / `GND.5` | Visual capture indicator |

---
## Wokwi Simulation
https://chiyaa5.github.io/IoT-Raspberry-Pie-Security-Camera-with-Cloud-Control/

## Repository Structure

```text
IoT-Raspberry-Pi-Security-Camera/
├── index.html                 # Interactive web page embedding the Wokwi simulation
├── security_cam.py            # Full Raspberry Pi 4 OpenCV + Telegram + Google Drive script
├── main.py                    # MicroPython firmware for Raspberry Pi Pico W (Wokwi)
├── diagram.json               # Wokwi circuit schematic and wiring configuration
├── test_drive_upload.py       # Standalone Google Drive API v3 upload verification script
├── screenshots/               # Simulation, Telegram alert, and Google Drive proof images
└── README.md                  # Project documentation
