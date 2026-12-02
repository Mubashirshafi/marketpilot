from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from marketpilot.seo.content_score import score_content
from marketpilot.seo.keyword_cluster import cluster_keywords
from marketpilot.campaigns.utm import build_utm
from marketpilot.social.captions import generate_caption

app = FastAPI(title="MarketPilot", version="0.1.0")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/utm")
async def utm(
    url: str = Form(...),
    source: str = Form(...),
    medium: str = Form(...),
    campaign: str = Form(...),
):
    return JSONResponse(build_utm(url, source, medium, campaign))


@app.post("/api/content-score")
async def content_score(text: str = Form(...)):
    return JSONResponse(score_content(text))


@app.post("/api/keywords")
async def keywords(keywords: str = Form(...)):
    items = [x.strip() for x in keywords.splitlines() if x.strip()]
    return JSONResponse({"clusters": cluster_keywords(items)})


@app.post("/api/caption")
async def caption(topic: str = Form(...), platform: str = Form("Instagram")):
    return JSONResponse({"caption": generate_caption(topic, platform)})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
