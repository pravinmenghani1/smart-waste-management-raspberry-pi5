import RPi.GPIO as GPIO
import time

# -------------------------------
# GPIO Setup
# -------------------------------
GPIO.setmode(GPIO.BCM)

TRIG = 23   # Physical Pin 16
ECHO = 24   # Physical Pin 18

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

# -------------------------------
# Bin Full Threshold
# -------------------------------
FULL_DISTANCE_CM = 9.0   # 9 cm = FULL

# -------------------------------
# Distance Measurement Function
# -------------------------------
def measure_distance():
    # Ensure trigger is LOW
    GPIO.output(TRIG, False)
    time.sleep(0.2)

    # Send 10 microsecond pulse
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    timeout = time.time() + 0.04  # 40 ms timeout

    pulse_start = None
    pulse_end = None

    # Wait for echo HIGH
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
        if pulse_start > timeout:
            return None

    # Wait for echo LOW
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()
        if pulse_end > timeout:
            return None

    if pulse_start and pulse_end:
        pulse_duration = pulse_end - pulse_start
        distance = pulse_duration * 17150
        return round(distance, 2)

    return None


# -------------------------------
# Main Loop
# -------------------------------
try:
    print("Smart Waste Bin Monitoring Started...\n")

    while True:
        distance = measure_distance()

        if distance is None:
            print("Measurement failed")
        else:
            print(f"Distance: {distance} cm")

            if distance <= FULL_DISTANCE_CM:
                print("🔴 BIN FULL")
            else:
                print("🟢 BIN NOT FULL")

        print("--------------------------")
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopping system...")
    GPIO.cleanup()
