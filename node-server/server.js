import express from "express";
import voiceRoutes from "./routes/voice.js";

const app = express();
app.use(express.json());
app.use("/voice", voiceRoutes);

app.listen(3000, () => {
  console.log("Node server running on 3000");
});
