const express = require("express");
const multer = require("multer");
const { exec } = require("child_process");
const cors = require("cors");
const path = require("path");
const fs = require("fs");

const app = express();
app.use(cors());

// Storage setup
const upload = multer({ dest: "uploads/" });

// ================== API: Upload + Run Script ==================
app.post("/upload", upload.single("file"), (req, res) => {
  const filePath = req.file.path;

  console.log("📂 File received:", filePath);

  // Run Python script
 exec(`python3 /home/bioinfo6/Utsav_Worl/saas-project/scripts/scripts.py ${filePath}`, (err, stdout, stderr) => {
    if (err) {
      console.error("❌ Script error:", stderr);
      return res.status(500).send(stderr);
    }

    console.log("✅ Script output:", stdout);

    // Example output file
    const outputFile = path.join(__dirname, "output.pdf");

    if (!fs.existsSync(outputFile)) {
      return res.json({ message: "Processed, but no output file found" });
    }

    res.download(outputFile);
  });
});

// ================== START SERVER ==================
app.listen(5000, () => {
  console.log("🚀 Server running on http://localhost:5000");
});
