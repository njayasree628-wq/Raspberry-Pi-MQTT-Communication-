
from gpiozero import Button
import paho.mqtt.client as mqtt

# Push button connected to GPIO 17
button = Button(17, pull_up=True)

# MQTT broker configuration
BROKER = "test.mosquitto.org"
PORT = 1883

# MQTT topic (must match receiver)
TOPIC = "jayasree/pi4/ledcontrol/83921"


# Callback function when connected to MQTT broker
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Transmitter connected to MQTT broker")
        print("Press the button to control the receiver LED")
    else:
        print("MQTT connection failed:", reason_code)


# Create MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="pi4_transmitter_83921"
)

client.on_connect = on_connect


# Main program
try:
    client.connect(BROKER, PORT, 60)
    client.loop_start()

    print("Waiting for button press...")

    while True:
        button.wait_for_press()
        client.publish(TOPIC, "ON")
        print("ON command sent")

        button.wait_for_release()
        client.publish(TOPIC, "OFF")
        print("OFF command sent")

except KeyboardInterrupt:
    print("Transmitter stopped")

finally:
    client.loop_stop()
    client.disconnect()
    button.close()
