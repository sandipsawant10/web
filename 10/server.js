const express = require("express");
const bodyParser = require("body-parser");
const stats = require("simple-statistics");

const app = express();
app.use(bodyParser.json());

// Sample normal transaction data
const transactionHistory = [100, 120, 110, 105, 115];

// Detect anomaly
function isAnomaly(amount) {
  const mean = stats.mean(transactionHistory);
  const standardDeviation = stats.standardDeviation(transactionHistory);

  const threshold = 2 * standardDeviation;

  return Math.abs(amount - mean) > threshold;
}

// API
app.post("/check-transaction", (request, response) => {
  const amount = request.body.amount;

  const fraud = isAnomaly(amount);

  response.json({
    amount: amount,
    fraudDetected: fraud,
  });
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});
