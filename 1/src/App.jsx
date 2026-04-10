import React, { useEffect, useRef, useState } from "react";
import * as cocoSsd from "@tensorflow-models/coco-ssd";
import "@tensorflow/tfjs";

export default function App() {
  const imageReference = useRef(null);
  const [detectedObject, setDetectedObject] = useState("");

  useEffect(() => {
    async function runDetection() {
      const model = await cocoSsd.load();

      if (!imageReference.current.complete) {
        await new Promise((resolve) => {
          imageReference.current.onload = resolve;
        });
      }

      const predictions = await model.detect(imageReference.current);

      if (predictions.length > 0) {
        setDetectedObject(predictions[0].class);
      }
    }

    runDetection();
  }, []);

  return (
    <div>
      <h2>Image Object Detection</h2>

      <img ref={imageReference} src="/image.png" alt="input" width="400" />

      <h3>Detected Object: {detectedObject}</h3>
    </div>
  );
}