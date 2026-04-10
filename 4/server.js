const express = require("express");
const bodyParser = require("body-parser");
const dialogflow = require("@google-cloud/dialogflow");
const uuid = require("uuid");

const app = express();
app.use(bodyParser.json());

// 🔴 Put your project ID here
const projectId = "mychatbot-491710";

// 🔴 Path to your service account file
const sessionClient = new dialogflow.SessionsClient({
  keyFilename: "service-account.json"
});

// Detect intent function
async function detectIntent(userMessage, sessionId) {
  const sessionPath = sessionClient.projectAgentSessionPath(
    projectId,
    sessionId
  );

  const request = {
    session: sessionPath,
    queryInput: {
      text: {
        text: userMessage,
        languageCode: "en-US"
      }
    }
  };

  const responses = await sessionClient.detectIntent(request);
  return responses[0].queryResult.fulfillmentText;
}

// API route
app.post("/chat", async (request, response) => {
  try {
    const userMessage = request.body.message;
    const sessionId = uuid.v4();

    const botReply = await detectIntent(userMessage, sessionId);

    response.json({ reply: botReply });
  } catch (error) {
    console.error(error);
    response.status(500).send("Error");
  }
});

// Start server
const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});