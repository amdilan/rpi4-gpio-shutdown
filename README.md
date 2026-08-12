## rpi4-gpio-shutdown
Simple systemd service that runs command "sudo shutdown now" after holding the corresponding button for 3 seconds. \
\
Hardware: Raspberry Pi 4 Model B \
OS: DietPi v10.6.x \
Python: 3.13 \
GPIO for Button: 18

### Instructions
Run the following commands after cloning the repository. \
Use "nano gpio_shutdown.py" and change "BUTTON_PIN" variable for your GPIO Button.
1. sudo apt update && sudo apt install -y python3 python3-rpi.gpio
2. sudo cp gpio_shutdown.py /usr/local/bin/gpio_shutdown.py
3. sudo chmod +x /usr/local/bin/gpio_shutdown.py
4. sudo cp gpio_shutdown.service /etc/systemd/system/gpio-shutdown.service
5. sudo systemctl daemon-reload
6. sudo systemctl enable gpio-shutdown.service
7. sudo systemctl start gpio-shutdown.service
8. sudo systemctl status gpio-shutdown.service
