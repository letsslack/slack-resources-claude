const sendMessageActionCallback = async ({ ack, client, body, logger }) => {
  try {
    await ack();
    
    // Get the channel ID from the button value
    const channelId = body.actions[0].value;
    
    // Send a message to the channel
    const result = await client.chat.postMessage({
      channel: channelId,
      text: "Another message from test-agent-app! 🎉",
      blocks: [
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": "Another message from *test-agent-app*! 🎉\n\nThis message was sent when you clicked the button!"
          }
        },
        {
          "type": "context",
          "elements": [
            {
              "type": "mrkdwn",
              "text": `Sent by <@${body.user.id}> at ${new Date().toLocaleTimeString()}`
            }
          ]
        }
      ]
    });
    
    // Update the original message to show the button was clicked
    await client.chat.update({
      channel: body.channel.id,
      ts: body.message.ts,
      text: "Button clicked! Another message was sent to the channel.",
      blocks: [
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": "✅ *Button clicked!* Another message was sent to the channel."
          }
        }
      ]
    });
    
    logger.info('Message sent via button action:', result);
  } catch (error) {
    logger.error('Error in send message action:', error);
  }
};

export { sendMessageActionCallback };
