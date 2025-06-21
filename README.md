# Garage Door Control Web Application

A Flask-based web application for remotely controlling garage doors via MQTT protocol. Designed for deployment on Google Cloud App Engine with cost optimization in mind.

## Features

- **Web-based Interface**: Modern, responsive UI built with Bootstrap
- **MQTT Integration**: Real-time communication with garage door controllers
- **Mobile-friendly**: Optimized for mobile devices and tablets
- **Real-time Status**: Live updates of garage door status
- **Cost-optimized**: Designed for Google Cloud App Engine free tier
- **Secure**: Environment-based configuration and input validation

## Prerequisites

- Python 3.9 or higher
- MQTT broker (for garage door communication)
- Google Cloud Account (for deployment)

## Local Development Setup

1. **Clone and navigate to the project:**
   ```bash
   cd garage-app
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your MQTT broker details
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Access the application:**
   Open your browser and go to `http://localhost:8080`

## Configuration

### Environment Variables

The application uses the following environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for session security | `your-secret-key-change-this` |
| `PORT` | Port number for the web server | `8080` |
| `MQTT_BROKER` | MQTT broker hostname or IP address | `localhost` |
| `MQTT_PORT` | MQTT broker port | `1883` |
| `MQTT_USERNAME` | MQTT broker username | (empty) |
| `MQTT_PASSWORD` | MQTT broker password | (empty) |
| `MQTT_TOPIC_COMMAND` | MQTT topic for sending commands | `garage/command` |
| `MQTT_TOPIC_STATUS` | MQTT topic for receiving status updates | `garage/status` |

### MQTT Protocol

The application expects the following MQTT message format:

**Commands** (published to `MQTT_TOPIC_COMMAND`):
- `open` - Open the garage door
- `close` - Close the garage door
- `toggle` - Toggle the garage door state

**Status Updates** (subscribed to `MQTT_TOPIC_STATUS`):
- `open` - Door is open
- `closed` - Door is closed
- `opening` - Door is opening
- `closing` - Door is closing

## Google Cloud App Engine Deployment

### Prerequisites
- Google Cloud SDK installed and configured
- Google Cloud project with App Engine enabled
- Billing account linked to the project

### Deployment Steps

1. **Update app.yaml with your configuration:**
   ```yaml
   env_variables:
     MQTT_BROKER: "your-actual-mqtt-broker-url"
     MQTT_USERNAME: "your-actual-username"
     MQTT_PASSWORD: "your-actual-password"
     SECRET_KEY: "your-actual-secret-key"
   ```

2. **Deploy to App Engine:**
   ```bash
   gcloud app deploy
   ```

3. **View your application:**
   ```bash
   gcloud app browse
   ```

### Cost Optimization Features

- **Basic Scaling**: Configured to use minimal instances
- **Resource Limits**: CPU and memory limits set for cost control
- **Health Checks**: Optimized intervals to reduce resource usage
- **Lightweight Dependencies**: Minimal package requirements

## API Endpoints

### GET `/`
Main web interface for garage door control.

### GET `/api/status`
Returns current garage door status in JSON format.

**Response:**
```json
{
  "door_state": "closed",
  "last_update": "2025-06-21 14:30:00",
  "connection_status": "connected"
}
```

### POST `/api/command`
Send commands to the garage door.

**Request:**
```json
{
  "command": "open"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Command open sent successfully"
}
```

### GET `/health`
Health check endpoint for monitoring.

## Security Considerations

- Change the default `SECRET_KEY` before deployment
- Use strong credentials for MQTT broker authentication
- Consider implementing user authentication for production use
- Use HTTPS in production (automatically provided by App Engine)
- Validate all user inputs and MQTT messages

## Troubleshooting

### Common Issues

1. **MQTT Connection Failed**
   - Check broker hostname/IP and port
   - Verify username/password credentials
   - Ensure broker is accessible from your deployment environment

2. **App Engine Deployment Issues**
   - Verify `requirements.txt` includes all dependencies
   - Check `app.yaml` configuration
   - Ensure Google Cloud SDK is properly configured

3. **Status Not Updating**
   - Verify MQTT topic configuration
   - Check that garage door controller is publishing to correct topic
   - Monitor browser console for JavaScript errors

### Logs

**Local Development:**
```bash
# Application logs are printed to console
python app.py
```

**Google Cloud App Engine:**
```bash
# View logs
gcloud app logs tail -s default
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Check the troubleshooting section above
- Review the logs for error messages
- Ensure your MQTT broker is properly configured
- Verify all environment variables are correctly set
