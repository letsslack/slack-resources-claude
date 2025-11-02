const { App } = require('@slack/bolt');
require('dotenv').config();

// Initialize your app with your bot token and signing secret
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN,
});

// Listens to incoming messages that contain "hello"
app.message('hello', async ({ message, say }) => {
  // say() sends a message to the channel where the event was triggered
  await say(`Hey there <@${message.user}>! 👋`);
});

// Listen for a slash command invocation
app.command('/hello', async ({ ack, body, client }) => {
  // Acknowledge the command request
  await ack();

  try {
    // Call views.open with the built-in client
    const result = await client.views.open({
      // Pass a valid trigger_id within 3 seconds of receiving it
      trigger_id: body.trigger_id,
      // View payload
      view: {
        type: 'modal',
        // View identifier
        callback_id: 'hello_modal',
        title: {
          type: 'plain_text',
          text: 'Hello World Modal'
        },
        blocks: [
          {
            type: 'section',
            text: {
              type: 'mrkdwn',
              text: 'Hello! This is a modal created by your Slack app. 🎉'
            }
          },
          {
            type: 'input',
            block_id: 'input_block',
            element: {
              type: 'plain_text_input',
              action_id: 'input_element'
            },
            label: {
              type: 'plain_text',
              text: 'What would you like to say?'
            }
          }
        ],
        submit: {
          type: 'plain_text',
          text: 'Submit'
        }
      }
    });
    console.log(result);
  }
  catch (error) {
    console.error(error);
  }
});

// Listen for a button click
app.action('button_click', async ({ ack, say }) => {
  // Acknowledge the action
  await ack();
  await say('Button clicked! 🔘');
});

// Listen for modal submissions
app.view('hello_modal', async ({ ack, body, view, client }) => {
  // Acknowledge the view submission
  await ack();

  // Do whatever you want with the input data - here we're using it
  // to respond to the user with a message
  const user = body.user.id;
  const input = view['state']['values']['input_block']['input_element']['value'];
  
  await client.chat.postEphemeral({
    channel: body.view.private_metadata,
    user: user,
    text: `You submitted: ${input}`
  });
});

// Listen for mentions in channels
app.event('app_mention', async ({ event, say }) => {
  await say({
    blocks: [
      {
        type: 'section',
        text: {
          type: 'mrkdwn',
          text: `Hi <@${event.user}>! 👋\n\nI'm your friendly Slack bot! Here's what I can do:`
        }
      },
      {
        type: 'section',
        text: {
          type: 'mrkdwn',
          text: '• Use `/hello` to open a modal\n• Say "hello" in a message to get a greeting\n• Click buttons to interact with me!'
        }
      },
      {
        type: 'actions',
        elements: [
          {
            type: 'button',
            text: {
              type: 'plain_text',
              text: 'Click me!'
            },
            action_id: 'button_click'
          }
        ]
      }
    ]
  });
});

// Start your app
(async () => {
  try {
    await app.start(process.env.PORT || 3000);
    console.log('⚡️ Bolt app is running!');
  } catch (error) {
    console.error('Unable to start App', error);
    process.exit(1);
  }
})();
