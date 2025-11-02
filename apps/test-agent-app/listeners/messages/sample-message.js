const sampleMessageCallback = async ({ context, say, client, logger, message }) => {
  try {
    const greeting = context.matches[0];
    
    // Send a rich message using Block Kit
    await say({
      text: `${greeting}, how are you?`,
      blocks: [
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": `${greeting}, how are you? 👋\n\nI'm the *test-agent-app* bot and I can send messages to channels!`
          }
        },
        {
          "type": "actions",
          "elements": [
            {
              "type": "button",
              "text": {
                "type": "plain_text",
                "text": "Send Another Message"
              },
              "action_id": "send_another_message",
              "value": message.channel
            }
          ]
        }
      ]
    });
    
    logger.info('Message sent to channel:', message.channel);
  } catch (error) {
    logger.error('Error in message callback:', error);
  }
};

export { sampleMessageCallback };
