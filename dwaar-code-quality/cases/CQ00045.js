function statusColor(status) {
  let color;
  switch (status) {
    case "failed":
      color = "red";
      
    case "running":
      color = "blue";
      break;
    default:
      color = "grey";
  }
  return color;
}

module.exports = { statusColor };
