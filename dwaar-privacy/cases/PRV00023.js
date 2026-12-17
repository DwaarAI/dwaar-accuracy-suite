const express = require("express");
const { createUser } = require("./users");

const router = express.Router();

router.post("/signup", async (req, res) => {
  const user = await createUser(req.body);
  console.log(`new signup ${user.email}`);
  res.status(201).json({ id: user.id });
});

module.exports = router;
