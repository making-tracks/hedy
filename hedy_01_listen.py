# Hedy | Study 01: listening for infrared activity
# SparkFun RP2350 IoT RedBoard, HX1838 receiver
# Receiver S -> IO28; + -> 3.3V; - -> GND.
# Run from Thonny. No third-party library required.

from machine import Pin
from time import sleep_ms

receiver = Pin(28, Pin.IN)
edges = 0

def count_pulse(pin):
    global edges
    if edges < 1000000:
        edges += 1

print("Hedy is ready.")
print("Enter starts a 3-second trial; q quits.")

while True:
    choice = input("Trial: ").strip().lower()
    if choice == "q":
        break
    edges = 0
    print("LISTENING NOW")
    receiver.irq(handler=count_pulse,
                 trigger=Pin.IRQ_FALLING, hard=True)
    try:
        sleep_ms(3000)
    finally:
        receiver.irq(handler=None)
    print("Falling edges:", edges)

print("Hedy has stopped.")

