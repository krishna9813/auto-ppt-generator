# Auto PPT Generator

Generate styled PowerPoint slides from bulk text + guidance using your own LLM API key.

## Features
- Paste text (Markdown, prose, etc.)
- Optional guidance for tone/use-case
- Upload PPTX/POTX template (style/colors reused)
- Download generated PPTX
- Powered by any OpenAI-compatible LLM (via your API key)

## Stack
- FastAPI backend (`main.py`)
- Bootstrap frontend (`templates/index.html`)
- PowerPoint manipulation via `python-pptx`

## Run locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Deploy (Render)
1. Push repo to GitHub.
2. On [Render](https://render.com), create Web Service.
3. Set **Start Command**:
   ```
   uvicorn main:app --host 0.0.0.0 --port 10000
   ```
4. Get your live demo link.

## License
MIT
