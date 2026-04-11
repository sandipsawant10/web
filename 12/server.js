const express = require("express");
const bodyParser = require("body-parser");

const app = express();
app.use(express.static(__dirname))
app.use(bodyParser.json());

// Dummy user
const userData = {
  username: "admin",
  password: "1234"
};

// Store OTP temporarily
let generatedOtp = null;

// Simulated normal login times (AI behavior data)
const normalLoginHours = [9, 10, 11, 18, 19];

// 🔹 AI-based risk detection
function isSuspiciousLogin(currentHour) {
  return !normalLoginHours.includes(currentHour);
}

// 🔹 Generate OTP
function generateOtp() {
  return Math.floor(1000 + Math.random() * 9000);
}

// Step 1: Login
app.post("/login", (request, response) => {
  const { username, password } = request.body;

  if (username !== userData.username || password !== userData.password) {
    return response.json({ success: false, message: "Invalid credentials" });
  }

  const currentHour = new Date().getHours();
  const suspicious = isSuspiciousLogin(currentHour);

  if (suspicious) {
    generatedOtp = generateOtp();

    console.log("OTP (for demo):", generatedOtp);

    return response.json({
      success: true,
      message: "Suspicious login detected. Enter OTP",
      requireOtp: true
    });
  }

  response.json({
    success: true,
    message: "Login successful (no OTP needed)",
    requireOtp: false
  });
});

// Step 2: Verify OTP
app.post("/verify-otp", (request, response) => {
  const { otp } = request.body;

  if (parseInt(otp) === generatedOtp) {
    generatedOtp = null;

    return response.json({
      success: true,
      message: "Login successful with OTP"
    });
  }

  response.json({
    success: false,
    message: "Invalid OTP"
  });
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});