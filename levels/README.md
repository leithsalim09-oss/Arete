# Levels

A daily-quest tracker for bulking: push-ups and squats as the strength quest, calories and protein as the nutrition quest, and AI meal-photo estimates. A static site plus one serverless function. Data stays in the browser (use Settings, Download backup).

## Deploy (Vercel, free)

1. Get a Gemini API key at https://aistudio.google.com/apikey
2. Import this repo in Vercel and set **Root Directory** to `levels`. No build command.
3. Add environment variables:
   - `GEMINI_API_KEY`: your key
   - `LEVELS_ACCESS_CODE`: any passphrase you choose (stops strangers using your key)
   - `GEMINI_MODEL`: optional, defaults to `gemini-2.5-flash`
4. Deploy, open the URL on your phone, Share, Add to Home Screen.
5. In the app: Status, Settings, enter the access code once.

The key lives only on the server (`api/estimate.js`). Photos are shrunk to 1024px in the browser before upload.
