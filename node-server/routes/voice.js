import express from "express";
import { sendToPython } from "../services/aiBridge.js";

const router = express.Router();

router.post("/input", async (req, res) => {
  const reply = await sendToPython(req.body.text);
  res.json({ reply });
});

export default router;
