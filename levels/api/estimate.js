// Vercel serverless function: estimates calories and protein for a meal with Google Gemini.
// Env vars: GEMINI_API_KEY (required), LEVELS_ACCESS_CODE (required), GEMINI_MODEL (optional).
const crypto = require("crypto");

const PROMPT = (hasImg, desc) =>
  "You are a sports nutritionist estimating a meal's calories and protein.\n" +
  (hasImg ? "Look at the attached photo of a meal. Identify each food and estimate realistic portion sizes from the plate, bowl or container size and typical serving sizes.\n" : "") +
  (desc ? 'The user adds this about the meal (trust it over the photo where they conflict): "' + desc + '"\n' : "") +
  "Be realistic, not optimistic: include cooking oil, sauces and dressings if likely. Use typical cooked weights.\n" +
  'Reply with ONLY JSON in this shape:\n{"name":"short meal name","items":[{"name":"food","portion":"e.g. ~200g cooked","kcal":number,"protein_g":number}],"confidence":"low|medium|high","note":"one short sentence on the main assumption or what would change the estimate"}';

function same(a, b) {
  const x = Buffer.from(String(a)), y = Buffer.from(String(b));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}

module.exports = async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ error: "method" });
  const want = process.env.LEVELS_ACCESS_CODE, key = process.env.GEMINI_API_KEY;
  if (!want || !key) return res.status(500).json({ error: "not_configured" });
  if (!same(req.headers["x-access-code"] || "", want)) return res.status(401).json({ error: "unauthorized" });

  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = null; } }
  if (!body || typeof body !== "object") return res.status(400).json({ error: "bad_request" });
  const desc = typeof body.desc === "string" ? body.desc.slice(0, 400).trim() : "";
  const image = typeof body.image === "string" ? body.image : "";
  if (!image && !desc) return res.status(400).json({ error: "bad_request" });
  if (image.length > 3_500_000 || (image && !/^[A-Za-z0-9+/=]+$/.test(image))) return res.status(400).json({ error: "image_rejected" });

  const parts = [{ text: PROMPT(!!image, desc) }];
  if (image) parts.push({ inline_data: { mime_type: "image/jpeg", data: image } });
  const model = process.env.GEMINI_MODEL || "gemini-2.5-flash";
  let r;
  try {
    r = await fetch("https://generativelanguage.googleapis.com/v1beta/models/" + encodeURIComponent(model) + ":generateContent", {
      method: "POST",
      headers: { "content-type": "application/json", "x-goog-api-key": key },
      body: JSON.stringify({ contents: [{ role: "user", parts }], generationConfig: { responseMimeType: "application/json", temperature: 0.2 } }),
    });
  } catch (e) { return res.status(502).json({ error: "upstream" }); }
  if (r.status === 429) return res.status(429).json({ error: "rate_limited" });
  if (!r.ok) return res.status(502).json({ error: "upstream" });

  let out;
  try {
    const j = await r.json();
    const text = (((j.candidates || [])[0] || {}).content || {}).parts;
    out = JSON.parse(text.map((p) => p.text || "").join("").replace(/^```(?:json)?|```$/g, "").trim());
  } catch (e) { return res.status(502).json({ error: "bad_model_output" }); }

  const items = (Array.isArray(out.items) ? out.items : []).slice(0, 20).map((i) => ({
    name: String(i.name || "Food").slice(0, 80),
    portion: String(i.portion || "").slice(0, 80),
    kcal: Math.max(0, Math.round(Number(i.kcal) || 0)),
    protein_g: Math.max(0, Math.round(Number(i.protein_g != null ? i.protein_g : i.protein) || 0)),
  }));
  if (!items.length) return res.status(502).json({ error: "bad_model_output" });
  return res.status(200).json({
    name: String(out.name || "Meal").slice(0, 80),
    items,
    confidence: ["low", "medium", "high"].includes(out.confidence) ? out.confidence : "medium",
    note: String(out.note || "").slice(0, 200),
  });
};
