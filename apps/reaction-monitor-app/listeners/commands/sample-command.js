const sampleCommandCallback = async ({ ack, respond, client, logger, command }) => {
  try {
    await ack();
    
    // Send a message explaining the app's functionality
    await respond({
      text: "Reaction Monitor App is running! 🎉",
      blocks: [
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": "*Reaction Monitor App* 🎉\n\nThis app monitors reactions in public channels and sends notifications when someone reacts with a smiley face emoji."
          }
        },
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": "*How it works:*\n• Monitors all public channels for reactions\n• Detects smiley face emojis (😊, 😀, 😄, etc.)\n• Sends detailed notifications via DM\n• Includes message content, channel info, and user details"
          }
        },
        {
          "type": "context",
          "elements": [
            {
              "type": "mrkdwn",
              "text": "Try reacting to any message in a public channel with a smiley face! 😊"
            }
          ]
        }
      ]
    });
    
    logger.info('Reaction monitor app info sent');
  } catch (error) {
    logger.error('Error in sample command:', error);
    await respond('Sorry, there was an error. Please try again.');
  }
};

export { sampleCommandCallback };
