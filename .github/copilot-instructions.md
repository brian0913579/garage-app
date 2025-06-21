# Copilot Instructions for Garage Door Control Web App

<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## Project Overview
This is a Flask web application for controlling garage doors via MQTT protocol. The app is designed to be deployed on Google Cloud App Engine with cost optimization in mind.

## Key Technologies
- **Flask**: Web framework for Python
- **MQTT**: Message protocol for garage door communication
- **Google Cloud App Engine**: Hosting platform
- **Bootstrap**: Frontend framework for responsive UI

## Development Guidelines
- Follow Flask best practices for route organization
- Use environment variables for sensitive configuration
- Implement proper error handling for MQTT connections
- Keep the UI simple and mobile-friendly
- Optimize for App Engine's free tier limits
- Use async patterns where appropriate to handle MQTT efficiently

## Security Considerations
- Implement authentication for garage door access
- Use HTTPS in production
- Validate all user inputs
- Secure MQTT broker connections

## Cost Optimization Notes
- Minimize instance startup time
- Use lightweight dependencies
- Implement proper caching strategies
- Consider using App Engine's automatic scaling features
