# Run EchoVision As An App

EchoVision is now both:

- an Anna native app through `anna-app.json`
- an installable web app through `ui/manifest.webmanifest`

## Option 1: Anna Native App

Submit or open the project root:

```text
C:\EchoVision
```

Anna should read:

```text
anna-app.json
```

## Option 2: Installable Mobile Web App

Host the `ui` folder on any local or public web server, then open:

```text
ui/index.html
```

On Android Chrome:

```text
Menu -> Add to Home screen -> Install
```

On iPhone Safari:

```text
Share -> Add to Home Screen
```

Camera and microphone usually require HTTPS or localhost.

## Local Test Server

From the project root:

```powershell
cd C:\EchoVision\ui
python -m http.server 8080
```

Then open:

```text
http://localhost:8080
```

