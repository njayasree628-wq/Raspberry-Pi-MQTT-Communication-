# Raspberry Pi MQTT-Based LED Control

## 1. Project Description

This project demonstrates wireless communication between two Raspberry Pi devices using the MQTT (Message Queuing Telemetry Transport) protocol.

The transmitter uses a push button to send ON and OFF commands to an MQTT broker. The receiver subscribes to the MQTT topic and controls an LED based on the commands received.

## 2. Hardware Requirements

| S.No. | Component | Quantity | Purpose |
|:---:|---|:---:|---|
| 1 | Raspberry Pi | 2 | Transmitter and Receiver |
| 2 | Push Button | 1 | Sends ON/OFF commands |
| 3 | LED | 1 | Indicates received commands |
| 4 | 220Ω Resistor | 1 | Limits current through LED |
| 5 | Breadboard | 1 | Circuit connections |
| 6 | Jumper Wires | As required | Hardware interfacing |
| 7 | Internet Connection | 1 | MQTT broker communication |

## 3. Software Requirements

- Raspberry Pi OS
- Python 3
- Thonny IDE
- GPIO Zero Library
- Paho MQTT Library
- MQTT Public Broker

## 4. Technologies Used

- Python
- Raspberry Pi
- GPIO Zero
- Paho MQTT
- MQTT Protocol

## 5. Hardware Connections

### Transmitter Connections

| S.No. | Component | Raspberry Pi Pin |
|:---:|---|---|
| 1 | Push Button | GPIO 17 (Physical Pin 11) |
| 2 | Other Button Terminal | GND |

### Receiver Connections

| S.No. | Component | Raspberry Pi Pin |
|:---:|---|---|
| 1 | LED Anode (+) | GPIO 18 (Physical Pin 12) through 220Ω resistor |
| 2 | LED Cathode (-) | GND |

## 6. MQTT Configuration

| Parameter | Configuration |
|---|---|
| MQTT Broker | `test.mosquitto.org` |
| Port Number | `1883` |
| MQTT Topic | `jayasree/pi4/ledcontrol/83921` |
| ON Command | `ON` |
| OFF Command | `OFF` |
| Transmitter Client ID | `pi4_transmitter_83921` |
| Receiver Client ID | `pi4_receiver_83921` |

**Note:** The MQTT topic must be identical in both transmitter and receiver programs.

## 7. Project Structure

```text
Raspberry-Pi-MQTT-Communication/
│
├── Transmitter_Communication.py
├── Receiver_Communication.py
└── README.md
```

## 8. Installation and Setup

Install the required Python libraries on both Raspberry Pi devices.

Open the Raspberry Pi Terminal and execute:

```bash
sudo apt update
sudo apt install python3-gpiozero python3-paho-mqtt -y
```

## 9. Execution Steps

### Step 1: Run the Receiver Program

On the receiver Raspberry Pi, open the terminal and execute:

```bash
python3 Receiver_Communication.py
```

Expected Output:

```text
Receiver connected to MQTT broker
Waiting for button command...
```

### Step 2: Run the Transmitter Program

On the transmitter Raspberry Pi, open another terminal and execute:

```bash
python3 Transmitter_Communication.py
```

Expected Output:

```text
Transmitter connected to MQTT broker
Press the button to control the receiver LED
Waiting for button press...
```

### Step 3: Test the Communication

- Press and hold the push button connected to the transmitter.
- The transmitter publishes the ON command to the MQTT broker.
- The receiver receives the ON command and switches ON the LED.
- Release the push button.
- The transmitter publishes the OFF command.
- The receiver receives the OFF command and switches OFF the LED.

## 10. Working Principle

1. The transmitter Raspberry Pi monitors the push button connected to GPIO 17.
2. When the button is pressed, the transmitter publishes an ON message to the MQTT broker.
3. The MQTT broker forwards the message to the subscribed receiver.
4. The receiver processes the received message and turns ON the LED connected to GPIO 18.
5. When the button is released, the transmitter publishes an OFF message.
6. The receiver processes the OFF message and turns OFF the LED.

## 11. Expected Result

Successful wireless LED control between two Raspberry Pi devices using MQTT communication.

The LED connected to the receiver Raspberry Pi responds to the push button connected to the transmitter Raspberry Pi.

## 12. Applications

- IoT-Based Automation
- Wireless Device Control
- Remote LED Switching
- Raspberry Pi Communication Systems
- Smart Home Applications

## 13. Conclusion

This project demonstrates wireless communication between two Raspberry Pi devices using the MQTT protocol.

It provides practical experience in Python programming, GPIO interfacing, MQTT messaging, and IoT-based communication.

## 14. Important Note

This project uses the public MQTT broker `test.mosquitto.org` on port `1883`.

Port 1883 does not provide encrypted communication or authentication by default. Use a unique MQTT topic and avoid transmitting sensitive information.
