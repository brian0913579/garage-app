from flask import Flask, render_template, request, jsonify, redirect, url_for
import paho.mqtt.client as mqtt
import json
import os
from datetime import datetime
import threading
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-change-this')

# MQTT Configuration
MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
MQTT_PORT = int(os.getenv('MQTT_PORT', '1883'))
MQTT_USERNAME = os.getenv('MQTT_USERNAME', '')
MQTT_PASSWORD = os.getenv('MQTT_PASSWORD', '')
MQTT_TOPIC_COMMAND = os.getenv('MQTT_TOPIC_COMMAND', 'garage/command')
MQTT_TOPIC_STATUS = os.getenv('MQTT_TOPIC_STATUS', 'garage/status')

# Global variables
garage_status = {
    'door_state': 'unknown',
    'last_update': None,
    'connection_status': 'disconnected'
}

mqtt_client = None

def on_connect(client, userdata, flags, rc):
    """Callback for when the client receives a CONNACK response from the server."""
    global garage_status
    if rc == 0:
        print("Connected to MQTT broker")
        garage_status['connection_status'] = 'connected'
        # Subscribe to status topic
        client.subscribe(MQTT_TOPIC_STATUS)
    else:
        print(f"Failed to connect to MQTT broker, return code {rc}")
        garage_status['connection_status'] = 'disconnected'

def on_message(client, userdata, msg):
    """Callback for when a PUBLISH message is received from the server."""
    global garage_status
    try:
        topic = msg.topic
        payload = msg.payload.decode()
        
        if topic == MQTT_TOPIC_STATUS:
            # Update garage status
            garage_status['door_state'] = payload
            garage_status['last_update'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"Garage status updated: {payload}")
    except Exception as e:
        print(f"Error processing MQTT message: {e}")

def init_mqtt():
    """Initialize MQTT client."""
    global mqtt_client
    try:
        mqtt_client = mqtt.Client()
        mqtt_client.on_connect = on_connect
        mqtt_client.on_message = on_message
        
        if MQTT_USERNAME and MQTT_PASSWORD:
            mqtt_client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
        
        mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
        mqtt_client.loop_start()
        return True
    except Exception as e:
        print(f"Failed to initialize MQTT: {e}")
        return False

def send_garage_command(command):
    """Send command to garage door via MQTT."""
    global mqtt_client
    if mqtt_client and garage_status['connection_status'] == 'connected':
        try:
            mqtt_client.publish(MQTT_TOPIC_COMMAND, command)
            return True
        except Exception as e:
            print(f"Failed to send command: {e}")
            return False
    return False

@app.route('/')
def index():
    """Main page showing garage door status and controls."""
    return render_template('index.html', status=garage_status)

@app.route('/api/status')
def api_status():
    """API endpoint to get current garage status."""
    return jsonify(garage_status)

@app.route('/api/command', methods=['POST'])
def api_command():
    """API endpoint to send commands to garage door."""
    data = request.get_json()
    command = data.get('command', '').lower()
    
    if command not in ['open', 'close', 'toggle']:
        return jsonify({'error': 'Invalid command'}), 400
    
    success = send_garage_command(command)
    
    if success:
        return jsonify({'success': True, 'message': f'Command {command} sent successfully'})
    else:
        return jsonify({'error': 'Failed to send command'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint for monitoring."""
    return jsonify({
        'status': 'healthy',
        'mqtt_connected': garage_status['connection_status'] == 'connected',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Initialize MQTT connection
    if init_mqtt():
        print("MQTT initialized successfully")
    else:
        print("Warning: MQTT initialization failed")
    
    # Run Flask app
    port = int(os.getenv('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=True)
