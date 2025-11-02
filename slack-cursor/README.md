# My Slack App

A modern Slack app built with Node.js and the official Slack Bolt framework. This app demonstrates various Slack features including slash commands, interactive buttons, modals, and message handling.

## Features

- **Slash Commands**: `/hello` command that opens an interactive modal
- **Message Handling**: Responds to messages containing "hello"
- **Interactive Elements**: Buttons and modals for user interaction
- **App Mentions**: Responds when the bot is mentioned in channels
- **Socket Mode**: Real-time communication without webhooks

## Prerequisites

- Node.js 18.0.0 or higher
- A Slack workspace where you have permission to install apps
- Slack CLI (recommended) or access to the Slack API dashboard

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Create a Slack App

#### Option A: Using Slack CLI (Recommended)

1. Install Slack CLI: https://api.slack.com/automation/cli/install
2. Login to your workspace: `slack login`
3. Create the app: `slack create --template bolt-js`
4. Or install this app: `slack app install`

#### Option B: Using Slack API Dashboard

1. Go to https://api.slack.com/apps
2. Click "Create New App" → "From an app manifest"
3. Select your workspace
4. Copy and paste the contents of `app_manifest.yml`
5. Click "Create"

### 3. Configure Environment Variables

1. Copy `env.example` to `.env`
2. Fill in your app's credentials:

```bash
cp env.example .env
```

Then edit `.env` with your actual values:
- `SLACK_BOT_TOKEN`: Your Bot User OAuth Token (starts with `xoxb-`)
- `SLACK_SIGNING_SECRET`: Your app's Signing Secret
- `SLACK_APP_TOKEN`: Your app's Socket Mode Token (starts with `xapp-`)

### 4. Run the App

```bash
# Development mode (with auto-restart)
npm run dev

# Production mode
npm start
```

The app will start on port 3000 by default.

## Usage

Once your app is running and installed in your Slack workspace:

1. **Try the slash command**: Type `/hello` in any channel
2. **Send a message**: Type "hello" in a channel where the bot is present
3. **Mention the bot**: Use `@YourBotName` to get a response with interactive buttons
4. **Click buttons**: Interact with the buttons in the bot's responses

## App Structure

```
├── src/
│   └── app.js          # Main application file
├── package.json        # Dependencies and scripts
├── app_manifest.yml    # Slack app configuration
├── env.example         # Environment variables template
└── README.md          # This file
```

## Key Features Explained

### Slash Commands
The `/hello` command demonstrates how to create interactive modals that respond to user input.

### Message Handling
The app listens for messages containing "hello" and responds with a greeting.

### Interactive Elements
- **Buttons**: Clickable elements that trigger actions
- **Modals**: Pop-up forms for collecting user input
- **Blocks**: Rich message formatting using Slack's Block Kit

### Socket Mode
This app uses Socket Mode for real-time communication, which means:
- No need to expose public URLs
- Easier development and testing
- Direct connection to Slack's servers

## Customization

### Adding New Features

1. **New Slash Commands**: Add them to `app_manifest.yml` and handle them in `app.js`
2. **New Interactive Elements**: Use Slack's Block Kit to create rich UI components
3. **Database Integration**: Add your preferred database (MongoDB, PostgreSQL, etc.)
4. **External APIs**: Integrate with third-party services

### Example: Adding a New Slash Command

1. Add to `app_manifest.yml`:
```yaml
slash_commands:
  - command: /weather
    description: Get weather information
    usage_hint: "city name"
```

2. Handle in `app.js`:
```javascript
app.command('/weather', async ({ ack, body, client }) => {
  await ack();
  // Your weather logic here
});
```

## Deployment

### Local Development
- Use `npm run dev` for development with auto-restart
- Use Socket Mode for easy local testing

### Production Deployment
- Deploy to platforms like Heroku, AWS, Google Cloud, or Railway
- Set environment variables in your deployment platform
- Consider using webhooks instead of Socket Mode for production

## Troubleshooting

### Common Issues

1. **"App not responding"**: Check your tokens and ensure the app is running
2. **"Invalid signature"**: Verify your `SLACK_SIGNING_SECRET`
3. **"Missing scope"**: Add required scopes in your app settings
4. **Socket Mode issues**: Ensure `SLACK_APP_TOKEN` is correct

### Debug Mode

Enable debug logging:
```javascript
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN,
  logLevel: 'debug'  // Add this line
});
```

## Resources

- [Slack Bolt Framework Documentation](https://slack.dev/bolt-js/)
- [Slack API Documentation](https://api.slack.com/)
- [Block Kit Builder](https://app.slack.com/block-kit-builder)
- [Slack CLI Documentation](https://api.slack.com/automation/cli)

## License

MIT
