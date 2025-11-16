import google.generativeai as genai
from PIL import Image

genai.configure(api_key="AIzaSyD9kWNd9_Eifg177DWIVrAQ8ScY7sQen9Q")

UI_PROMPT = """
You are a UI analysis engine for a QA test generation tool.

Given a UI screenshot:
- Identify the screen purpose
- List all visible UI components
- List all actions a user can take
- Describe any input fields, buttons, modals, scrollable areas
- Extract any user flows implied by the interface
- Output JSON ONLY in this structure:

{
  "screen_name": "",
  "purpose": "",
  "components": [
     {"type": "", "label": "", "details": ""}
  ],
  "user_actions": [],
  "notes": ""
}
"""


def parse_ui_image(image_path: str) -> dict:
    img = Image.open(image_path)

    # Use gemini-2.5-flash which is available and supports vision
    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content([UI_PROMPT, img])

    try:
        import json
        # Extract JSON from response text (may be wrapped in markdown)
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.startswith("```"):
            text = text[3:]
        if text.endswith("```"):
            text = text[:-3]
        return json.loads(text.strip())
    except Exception as e:
        return {"error": f"Failed to parse JSON: {str(e)}", "raw": response.text}
