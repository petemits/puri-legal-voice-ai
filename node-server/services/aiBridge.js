import axios from "axios";

export async function sendToPython(text) {
  const response = await axios.post("http://localhost:5000/process", {
    text: text
  });
  return response.data.reply;
}
