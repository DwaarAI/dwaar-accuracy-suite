const Analytics = require("analytics-node");

const analytics = new Analytics(process.env.SEGMENT_WRITE_KEY);

function onSignup(user) {
  analytics.identify({
    userId: user.id,
    traits: { email: user.email, name: user.fullName },
  });
}

module.exports = { onSignup };
