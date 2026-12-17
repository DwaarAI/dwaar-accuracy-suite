const Analytics = require("analytics-node");

const analytics = new Analytics(process.env.SEGMENT_WRITE_KEY);

function onSignup(user) {
  analytics.identify({
    userId: user.id,
    traits: { plan: user.plan, signupSource: user.signupSource },
  });
}

module.exports = { onSignup };
