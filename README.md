# EchoVision — Native Anna AI Ecosystem App

EchoVision is an accessibility assistant built for the **Anna AI-Native App Hackathon**. It leverages local physical device permissions paired with deep cloud vision reverse-sampling APIs to safely guide blind or visually impaired users through physical surroundings without needing physical interface sight references.

## Key Architecture Integrations
- **Manifest Setup:** Registered inside standard `anna-app.json` declaration bounds.
- **Executa Standard Integration:** The backend module handles strict JSON-RPC standard streams over standard terminal stream pipes (`stdio`), resolving standard `tools/call` events natively.
- **Reverse Multi-modal Sampling:** Pipes raw base64 frame buffers straight through Anna's native model layers with `sampling/createMessage`.

## Local Validation Testing
To manually test that your platform process discovery packet maps clean configurations on the platform layer, pipe an initialization test string directly into the tool thread inside your project terminal:

```bash
node tool/echovision_tool.js