# AI-Adaptive Study Dashboard

AI-Adaptive Study Dashboard is a browser-based AI/HCI demonstration project for the Adaptive UI using AI/HCI assignment. It uses a local, rule-based adaptation engine to personalize a study dashboard from explicit user preferences and local interaction behavior.

## How to Run Locally

```bash
npm install
npm start
```

Open `http://127.0.0.1:3000` in a browser.

The project has no paid APIs, cloud services, or secret keys. All preferences and interaction logs are stored locally in the browser with `localStorage`.

## Adaptive UI Features

- User profile selection: Beginner, Intermediate, Advanced.
- Goal selection: Learn Fast, Reduce Stress, Deep Focus.
- Accessibility preference: Default, High Contrast, Large Text.
- Behavioral adaptation from interaction count, completed tasks, and preferred study block.
- AI Adaptation Engine panel explaining why the interface changed.
- Local persistence on reload through `localStorage`.
- Visible local-only interaction log.

The adaptation engine is AI-inspired and rule-based. It does not call an external model. The implementation combines user model, goal model, behavior model, and accessibility model signals to choose a guided, balanced, dense, calm, or focus-oriented layout.

## Screenshot List

Screenshots are generated from the live browser version of the project:

- `screenshots/01-default-dashboard.png`
- `screenshots/02-beginner-large-text.png`
- `screenshots/03-advanced-focus-mode.png`
- `screenshots/04-high-contrast-adaptation.png`
- `screenshots/05-returning-user-localstorage.png`

To regenerate screenshots:

```bash
npm install
npx playwright install chromium
npm run screenshots
```

## Report Files

The academic report is included in:

- `report/Adaptive_UI_AI_HCI_Report.md`
- `report/Adaptive_UI_AI_HCI_Report.docx`
- `report/Adaptive_UI_AI_HCI_Report.pdf`

To regenerate the Markdown and DOCX report:

```bash
python3 scripts/generate-report.py
```

## GitHub Repository URL

https://github.com/saireddy3333/adaptive-ui-ai-hci-project

## AI Tools Disclosure

AI-based tools, including ChatGPT/Codex, were used to assist with planning, drafting, code generation, debugging, screenshot automation, and report organization. The final implementation and report were reviewed and edited by the student.
