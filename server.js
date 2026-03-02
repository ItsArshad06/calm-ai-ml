const express = require("express");
const path = require("path");

const app = express();
const PORT = 3000;

// Middleware
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve static frontend files
app.use(express.static(path.join(__dirname, "public")));

app.get("/", (req, res) => {
  res.sendFile(path.join(__dirname, "public", "index.html"));
});

// 🔥 Ollama Chat Route (Short Replies Optimized)
app.post("/chat", async (req, res) => {
  try {
    const userMessage = req.body.message;

    const response = await fetch("http://localhost:11434/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "llama3",
        prompt: "Reply briefly and clearly in 1-3 short sentences.\n\nUser: " + userMessage,
        stream: false,
        options: {
          num_predict: 70,
          temperature: 0.4
        }
      })
    });

    const data = await response.json();

    res.json({
      reply: data.response.trim()
    });

  } catch (error) {
    console.error("Ollama Error:", error);
    res.status(500).json({ reply: "AI error occurred." });
  }
});

app.listen(PORT, () => {
  console.log(`🚀 Server running at http://localhost:${PORT}`);
});