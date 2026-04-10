import * as tensorflow from "@tensorflow/tfjs";
import * as mobilenet from "@tensorflow-models/mobilenet";

const videoElement = document.getElementById("webcam");
const resultElement = document.getElementById("result");

// Setup webcam
async function setupCamera() {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
  videoElement.srcObject = stream;

  return new Promise((resolve) => {
    videoElement.onloadedmetadata = () => resolve(videoElement);
  });
}

// Run prediction
async function startApp() {
  const model = await mobilenet.load();

  await setupCamera();

  predictFrame(model);
}

async function predictFrame(model) {
  const predictions = await model.classify(videoElement);

  resultElement.innerText = `Prediction: ${predictions[0].className} (${Math.round(predictions[0].probability * 100)}%)`;

  requestAnimationFrame(() => predictFrame(model));
}

startApp();
  