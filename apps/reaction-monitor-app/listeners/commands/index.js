import { sampleCommandCallback } from './sample-command.js';

export const register = (app) => {
  app.command('/reaction-monitor', sampleCommandCallback);
};
