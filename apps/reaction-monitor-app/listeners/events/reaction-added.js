const reactionAddedCallback = async ({ event, client, logger }) => {
  try {
    // Slack sends emoji names like "grinning", "smile", "smiley", etc.
    const smileyNames = new Set([
      'grinning',
      'smiley',
      'smile',
      'slightly_smiling_face',
      'grin',
      'grinning_face_with_smiling_eyes',
      'upside_down_face',
      'wink',
      'blush',
      'relaxed',
    ]);

    if (!smileyNames.has(event.reaction)) {
      logger.info(`Reaction ${event.reaction} not in smiley set, ignoring.`);
      return;
    }

    logger.info(`Smiley face reaction detected: ${event.reaction} by user ${event.user} on message ${event.item.ts} in channel ${event.item.channel}`);

    // Get the message details
    const messageResult = await client.conversations.history({
      channel: event.item.channel,
      latest: event.item.ts,
      limit: 1,
      inclusive: true
    });

    if (!messageResult.messages || messageResult.messages.length === 0) {
      logger.error('Could not retrieve message details');
      return;
    }

    const message = messageResult.messages[0];
    
    // Get channel information
    const channelResult = await client.conversations.info({
      channel: event.item.channel
    });

    if (!channelResult.channel) {
      logger.error('Could not retrieve channel information');
      return;
    }

    const channel = channelResult.channel;
    
    // Get user information
    const userResult = await client.users.info({
      user: event.user
    });

    if (!userResult.user) {
      logger.error('Could not retrieve user information');
      return;
    }

    const user = userResult.user;

    // Get the original message author
    const messageAuthorResult = await client.users.info({
      user: message.user
    });

    const messageAuthor = messageAuthorResult.user;

    // Open (or find) a DM with the user who should receive alerts (for now: reactor)
    const dmOpen = await client.conversations.open({ users: event.user });
    if (!dmOpen.ok || !dmOpen.channel) {
      logger.error('Failed to open DM channel');
      return;
    }

    const dmResult = await client.chat.postMessage({
      channel: dmOpen.channel.id,
      text: `🎉 Smiley Face Reaction Alert!`,
      blocks: [
        {
          "type": "header",
          "text": {
            "type": "plain_text",
            "text": "🎉 Smiley Face Reaction Alert!"
          }
        },
        {
          "type": "section",
          "fields": [
            {
              "type": "mrkdwn",
              "text": `*Reaction:* :${event.reaction}:`
            },
            {
              "type": "mrkdwn",
              "text": `*Reacted by:* <@${event.user}>`
            },
            {
              "type": "mrkdwn",
              "text": `*Channel:* <#${event.item.channel}>`
            },
            {
              "type": "mrkdwn",
              "text": `*Message Author:* <@${message.user}>`
            }
          ]
        },
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": `*Original Message:*\n> ${message.text || 'No text content'}`
          }
        },
        {
          "type": "context",
          "elements": [
            {
              "type": "mrkdwn",
              "text": `Channel: ${channel.name} | Message: ${event.item.ts}`
            }
          ]
        }
      ]
    });

    logger.info('DM sent successfully:', dmResult);
  } catch (error) {
    logger.error('Error in reaction callback:', error);
  }
};

export { reactionAddedCallback };

