const express = require("express");
const Sentiment = require('sentiment');

const app = express();
const sentimentAnalyzer = new Sentiment();

app.use(express.json());
app.use(express.static(__dirname)); // serve frontend

// API for sentiment analysis
app.post("/analyze", (request, response) => {
  const userText = request.body.text;

  const result = sentimentAnalyzer.analyze(userText);

  let sentimentLabel = "Neutral";
  if (result.score > 0) sentimentLabel = "Positive";
  else if (result.score < 0) sentimentLabel = "Negative";

  response.json({
    score: result.score,
    sentiment: sentimentLabel,
  });
});

app.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
