const sampleCommandCallback = async ({ ack, respond, client, logger, command }) => {
  try {
    await ack();
    
    logger.info('Command received:', command);
    
    // Send a simple message first to test
    const result = await client.chat.postMessage({
      channel: command.channel_id,
     text: `Hello from test-agent-app! 🚀\n\nThis message was sent using the /sample-command slash command.`
    });
    
    // Respond to the user who ran the command
    await respond({
      text: "Message sent successfully to the channel! ✅",
      response_type: "ephemeral"
    });
    
    logger.info('Message sent successfully:', result);
  } catch (error) {
    logger.error('Error sending message:', error);
    await respond({
      text: `Sorry, there was an error: ${error.message}`,
      response_type: "ephemeral"
    });
  }
};

export { sampleCommandCallback };
