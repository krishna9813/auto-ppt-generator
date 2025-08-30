from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
import tempfile, os, io, requests, json
from pptx import Presentation

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate")
async def generate_ppt(
    request: Request,
    text: str = Form(...),
    guidance: str = Form(""),
    api_key: str = Form(...),
    ppt_template: UploadFile = None
):
    # Save uploaded template
    template_path = None
    if ppt_template:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pptx") as f:
            f.write(await ppt_template.read())
            template_path = f.name

    # Call LLM API (OpenAI-style endpoint expected)
    # Example: convert text into JSON slide structure
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    messages = [
        {"role": "system", "content": "You are a helpful assistant that converts text into PowerPoint slide structure."},
        {"role": "user", "content": f"Guidance: {guidance}\nText: {text}\nPlease output JSON: [{{'title':..., 'bullets':[...]}}]"}
    ]
    payload = {"model": "gpt-4o-mini", "messages": messages}
    try:
        r = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload, timeout=30)
        r.raise_for_status()
        data = r.json()
        content = data["choices"][0]["message"]["content"]
        slides = json.loads(content)
    except Exception as e:
        slides = [{"title": "Error", "bullets": [f"Failed to parse LLM output: {str(e)}"]}]

    # Create new PPTX
    if template_path:
        prs = Presentation(template_path)
    else:
        prs = Presentation()

    # For each slide, add layout
    for s in slides:
        try:
            slide_layout = prs.slide_layouts[1]  # Title + Content
            slide = prs.slides.add_slide(slide_layout)
            title_placeholder = slide.shapes.title
            content_placeholder = slide.placeholders[1]
            title_placeholder.text = s.get("title","Slide")
            content_placeholder.text = "\n".join(s.get("bullets",[]))
        except Exception as e:
            continue

    out_path = os.path.join(tempfile.gettempdir(), "generated.pptx")
    prs.save(out_path)
    return FileResponse(out_path, media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation", filename="generated.pptx")
