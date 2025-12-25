import time
import board
import busio
import paj7620
from luma.led_matrix.device import max7219
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from luma.core.virtual import viewport
from luma.core.legacy import show_message
from luma.core.legacy.font import proportional, CP437_FONT

# Initialize the I2C bus
i2c = busio.I2C(board.SCL, board.SDA)
serial = spi(port=0, device=0, gpio=noop())
device = max7219(serial, cascaded=1, block_orientation=0)

# Initialize the PAJ7620 sensor
sensor = paj7620.PAJ7620Gesture(i2c)

print("PAJ7620 Gesture Sensor Test")

while True:
    # Read gestures from the sensor
    gestures = sensor.read()

    # The read() method returns a flag for the detected gesture.
    # Check if a gesture was detected (gestures will be non-zero).
    if (gestures == 1):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, "^", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)

        time.sleep(0.5) # Small delay to prevent spamming the serial output

    elif (gestures == 2):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, "v", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)

        time.sleep(0.5) # Small delay to prevent spamming the serial output

    elif (gestures == 4):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, "<", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)
        time.sleep(0.5) # Small delay to prevent spamming the serial output

    elif (gestures == 8):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, ">", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)
        time.sleep(0.5) # Small delay to prevent spamming the serial output

    elif (gestures == 16):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, "X", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)
        time.sleep(0.5) # Small delay to prevent spamming the serial output

    elif (gestures == 32):
        print(f"Detected gesture: {gestures}")
        # You can add logic here to act on specific gesture values
        # (e.g., UP, DOWN, LEFT, RIGHT, FORWARD, BACKWARD, etc.)
        show_message(device, "x", fill="white", font=proportional(CP437_FONT), scroll_delay=0.04)        
        time.sleep(0.5) # Small delay to prevent spamming the serial output