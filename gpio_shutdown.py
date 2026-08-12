#!/usr/bin/env python3
import RPi.GPIO as GPIO
import subprocess
import time

# Use Broadcom SOC pin numbering
GPIO.setmode(GPIO.BCM)
BUTTON_PIN = 18

# Set up GPIO 18 as input with internal pull-up resistor
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Define hold threshold in seconds
HOLD_TIME = 3.0

try:
    while True:
        # Check if button is pressed (LOW)
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            press_time = time.time()
            pressed_firmly = True
            
            # Check duration of the press
            while GPIO.input(BUTTON_PIN) == GPIO.LOW:
                if (time.time() - press_time) >= HOLD_TIME:
                    # Trigger shutdown once 3 seconds are reached
                    subprocess.run(["sudo", "shutdown", "now"])
                    break
                time.sleep(0.05)
                
        time.sleep(0.1)

except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
