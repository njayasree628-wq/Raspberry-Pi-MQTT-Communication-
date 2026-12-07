
from gpiozero import LED
import paho.mqtt.client as mqtt

# LED connected to GPIO 18
led = LED(18)

# MQTT broker configuration
BROKER = "test.mosquitto.org"
PORT = 1883

# MQTT topic (must match transmitter)
TOPIC = "jayasree/pi4/ledcontrol/83921"


# Callback function when connected
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Receiver connected to MQTT broker")
        client.subscribe(TOPIC)
        print("Waiting for button command...")
    else:
        print("MQTT connection failed:", reason_code)


# Callback function when a message is received
def on_message(client, userdata, message):
    command = message.payload.decode().strip()

    if command == "ON":
        led.on()
        print("LED ON")

    elif command == "OFF":
        led.off()
        print("LED OFF")


# Create MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="pi4_receiver_83921"
)

client.on_connect = on_connect
client.on_message = on_message


# Main program
try:
    led.off()
    client.connect(BROKER, PORT, 60)
    client.loop_forever()

except KeyboardInterrupt:
    print("Receiver stopped")

finally:
    led.off()
    led.close()
    client.disconnect()
