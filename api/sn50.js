export default async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  try {
    const r = await fetch("https://synth.arbos.life/latest/status.json");
    const body = await r.text();
    res.setHeader("Content-Type", "application/json");
    res.setHeader("Cache-Control", "public, max-age=30");
    res.status(r.status).send(body);
  } catch (e) {
    res.status(502).json({ error: "SN50 status unreachable" });
  }
}
