import { sampleActionCallback } from './sample-action.js';
import { sendMessageActionCallback } from './send-message-action.js';

export const register = (app) => {
  app.action('sample_action_id', sampleActionCallback);
  app.action('send_another_message', sendMessageActionCallback);
};
