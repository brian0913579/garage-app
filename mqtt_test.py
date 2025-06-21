#!/usr/bin/env python3
"""
Test script for MQTT connectivity and garage door commands.
This script can be used to simulate garage door responses during development.
"""

import paho.mqtt.client as mqtt
import time
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
MQTT_PORT = int(os.getenv('MQTT_PORT', '1883'))
MQTT_USERNAME = os.getenv('MQTT_USERNAME', '')
MQTT_PASSWORD = os.getenv('MQTT_PASSWORD', '')
MQTT_TOPIC_COMMAND = os.getenv('MQTT_TOPIC_COMMAND', 'garage/command')
MQTT_TOPIC_STATUS = os.getenv('MQTT_TOPIC_STATUS', 'garage/status')

# Simulated garage door state
door_state = 'closed'


def on_connect(client, userdata, flags, rc):
    """Callback for when the client receives a CONNACK response."""
    if rc == 0:
        print("Connected to MQTT broker")
        client.subscribe(MQTT_TOPIC_COMMAND)
        # Send initial status
        client.publish(MQTT_TOPIC_STATUS, door_state)
        print(f"Published initial status: {door_state}")
    else:
        print(f"Failed to connect to MQTT broker, return code {rc}")


def on_message(client, userdata, msg):
    """Callback for when a PUBLISH message is received from the server."""
    global door_state
    
    try:
        topic = msg.topic
        payload = msg.payload.decode()
        
        if topic == MQTT_TOPIC_COMMAND:
            print(f"Received command: {payload}")
            
            if payload == 'open':
                door_state = 'opening'
                client.publish(MQTT_TOPIC_STATUS, door_state)
                print(f"Published status: {door_state}")
                
                # Simulate door opening delay
                time.sleep(2)
                door_state = 'open'
                client.publish(MQTT_TOPIC_STATUS, door_state)
                print(f"Published status: {door_state}")
                
            elif payload == 'close':
                door_state = 'closing'
                client.publish(MQTT_TOPIC_STATUS, door_state)
                print(f"Published status: {door_state}")
                
                # Simulate door closing delay
                time.sleep(2)
                door_state = 'closed'
                client.publish(MQTT_TOPIC_STATUS, door_state)
                print(f"Published status: {door_state}")
                
            elif payload == 'toggle':
                if door_state in ['closed', 'closing']:
                    door_state = 'opening'
                    client.publish(MQTT_TOPIC_STATUS, door_state)
                    print(f"Published status: {door_state}")
                    
                    time.sleep(2)
                    door_state = 'open'
                    client.publish(MQTT_TOPIC_STATUS, door_state)
                    print(f"Published status: {door_state}")
                else:
                    door_state = 'closing'
                    client.publish(MQTT_TOPIC_STATUS, door_state)
                    print(f"Published status: {door_state}")
                    
                    time.sleep(2)
                    door_state = 'closed'
                    client.publish(MQTT_TOPIC_STATUS, door_state)
                    print(f"Published status: {door_state}")
                    
    except Exception as e:
        print(f"Error processing MQTT message: {e}")


def main():
    """Main function to run the MQTT test client."""
    print("Starting MQTT test client...")
    print(f"Broker: {MQTT_BROKER}:{MQTT_PORT}")
    print(f"Command topic: {MQTT_TOPIC_COMMAND}")
    print(f"Status topic: {MQTT_TOPIC_STATUS}")
    print("Press Ctrl+C to exit")
    
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    
    if MQTT_USERNAME and MQTT_PASSWORD:
        client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
    
    try:
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        client.disconnect()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
