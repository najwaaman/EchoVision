# EchoVision Feature Summary

EchoVision is an Anna native AI assistant for blind and visually impaired users. It combines camera understanding, voice commands, text-to-speech, multilingual responses, hazard warnings, and emergency support.

## Active MVP Features

- Live camera feed
- Image capture
- Voice input using speech to text
- Voice output using text to speech
- Multi-language support: English, Hindi, Tamil, Malayalam
- AI question interface through voice commands
- Navigation assistant prompts
- Obstacle detection and warning
- Smart scene description
- Text reading for signboards and documents
- Currency recognition prompt
- People and object counting prompt
- Emergency SOS button
- Location sharing
- Real-time camera analysis through auto-scan voice command
- Hands-free voice commands
- Vibration alerts for hazards
- Repeat-that command using Anna storage when available

## Architecture

- Anna native app manifest: `anna-app.json`
- Frontend runtime: `ui/index.html`
- Logo asset: `ui/logo.svg`
- Anna tool backend: `tool/echovision_tool.js`
- React frontend path: ready to migrate if the hackathon requires a React build
- FastAPI backend path: ready to extend if the app needs a separate API service

## Demo Voice Commands

```text
what is around me
read text
repeat that
currency
count people
navigation
real time
emergency
English
Hindi
Tamil
Malayalam
```

