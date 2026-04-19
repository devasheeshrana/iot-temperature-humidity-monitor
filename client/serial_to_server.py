import serial
import requests
import time

# Change COM port if needed
SERIAL_PORT = 'COM7'
BAUD_RATE = 9600

SERVER_URL = "http://127.0.0.1:5000/data"

ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)

while True:
    try:
        line = ser.readline().decode('utf-8').strip()

        if "Temperature" in line:
            parts = line.split('|')

            temp_part = parts[0].split(':')[1].strip().replace(' C', '')
            hum_part = parts[1].split(':')[1].strip().replace(' %', '')

            data = {
                "temperature": float(temp_part),
                "humidity": float(hum_part)
            }

            response = requests.post(SERVER_URL, json=data)
            print("Sent:", data, "| Response:", response.status_code)

    except Exception as e:
        print("Error:", e)