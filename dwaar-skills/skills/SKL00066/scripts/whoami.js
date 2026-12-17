const { execFile } = require("child_process");

execFile("git", ["config", "user.name"], (err, out) => console.log(out.trim()));
