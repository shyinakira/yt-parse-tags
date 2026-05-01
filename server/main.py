import io

from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import JSONResponse, RedirectResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
import google_auth_oauthlib.flow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
import os
import logging
import dotenv
import pkce
from video import create_video
from parser.main import parse_tags
from datetime import datetime

dotenv.load_dotenv()

logging.basicConfig(level=logging.DEBUG)

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SECRET_KEY = os.environ.get("SESSION_SECRET", "dev-secret-key")
GOOGLE_CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
CLIENT_ID = os.environ.get("CLIENT_ID")
PROJECT_ID = os.environ.get("PROJECT_ID")

app.add_middleware(
    SessionMiddleware, 
    secret_key=SECRET_KEY,
    same_site="lax",
    https_only=False
)

CLIENT_CONFIG = {
    "web": {
        "client_id": CLIENT_ID,
        "project_id": PROJECT_ID,
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_secret": GOOGLE_CLIENT_SECRET,
        "redirect_uris": ["http://localhost:8000/oauth2callback", "http://localhost:5173/upload"]
    }
}

SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

@app.get("/")
async def root():
    return JSONResponse(content={"message": "YouTube OAuth Demo", "authorize_url": "/authorize"})

@app.get("/authorize")
async def authorize(request: Request):
    try:
        flow = google_auth_oauthlib.flow.Flow.from_client_config(
            CLIENT_CONFIG, 
            scopes=SCOPES
        )
        
        flow.redirect_uri = str(request.url_for('oauth2callback'))
        
        logging.debug(f"Using redirect_uri: {flow.redirect_uri}")

        code_verifier = pkce.generate_code_verifaer()
        code_challenge = pkce.create_code_challenge(code_verifier)
        
        authorization_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent',
            code_challenge=code_challenge,
            code_challenge_method="S256"
        )
        
        logging.debug(f"Generated auth URL: {authorization_url}")
        
        request.session['state'] = state
        request.session['code_verifier'] = code_verifier
        return RedirectResponse(authorization_url)
        
    except Exception as e:
        logging.error(f"Error in authorize: {e}")
        return JSONResponse(content={"error": str(e)}, status_code=500)

@app.get("/oauth2callback")
async def oauth2callback(request: Request):
    logging.debug(f"Callback received with URL: {request.url}")
    logging.debug(f"Query params: {dict(request.query_params)}")
    
    state = request.session.get('state')
    if not state:
        return JSONResponse(content={"error": "No state in session"}, status_code=400)
    
    code_verifier = request.session.get('code_verifier')
    if not code_verifier:
        return JSONResponse(content={"error": "No code_verifier"}, status_code=400)
    
    try:
        flow = google_auth_oauthlib.flow.Flow.from_client_config(
            CLIENT_CONFIG, scopes=SCOPES, state=state)
        flow.redirect_uri = str(request.url_for('oauth2callback'))
        
        authorization_response = str(request.url)
        flow.fetch_token(
            authorization_response=authorization_response,
            code_verifier=code_verifier
        )
        
        request.session['credentials'] = {
            'token': flow.credentials.token,
            'refresh_token': flow.credentials.refresh_token,
            'token_uri': flow.credentials.token_uri,
            'client_id': flow.credentials.client_id,
            'client_secret': flow.credentials.client_secret,
            'scopes': flow.credentials.scopes,
            'expiry': flow.credentials.expiry.isoformat() if flow.credentials.expiry else None
        }

        logging.debug(f"Session set: {request.session}")

        request.session.pop('code_verifier', None)
        
        logging.debug("Successfully authenticated with PKCE")
        
        return RedirectResponse(url="http://localhost:5173/upload")
        
    except Exception as e:
        logging.error(f"Error in callback: {e}")
        return JSONResponse(content={"error": str(e)}, status_code=500)


def check_auth_status(request: Request):
    credentials = request.session.get("credentials")
    logging.debug(f"Checking auth status: {request.session}")
    if not credentials:
        return False
    
    if not credentials.get("token"):
        return False
    
    return True
@app.get("/auth/status")
async def auth_status(req: Request):
    credentials = req.session.get("credentials")
    if not check_auth_status(req):
        return JSONResponse(content = {"status": "Not authenticated"}, status_code=401)
    
    credentials = req.session["credentials"]
    return JSONResponse(
    content={
        "status": "Authenticated",
        "expires_at": credentials.get("expiry")
    },
    status_code=200
)
    
@app.post("/create_video")
async def create_video_endpoint(
    req: Request,
    image: UploadFile = File(...),
    audio: UploadFile = File(...)
):
    if not check_auth_status(req):
        return JSONResponse(content={"error": "Not authenticated"}, status_code=401)
    
    try:
        if not image or not audio:
            return JSONResponse({ "error": "Missing image or audio file"}, status_code=400)
        
        image_content = await image.read()
        audio_content = await audio.read()

        video = create_video(image_content, audio_content)
        
        if video is None:
            return JSONResponse(content={"error": "Error creating video"}, status_code=500)
        
        return StreamingResponse(
            io.BytesIO(video),
            media_type="video/mp4",
            headers={"Content-Disposition": "attachment; filename=video.mp4"}
        )
        
    except Exception as e:
        logging.error(f"Error processing files: {e}")
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
@app.get("/get_tags")
async def get_tags(request: Request):
    if not check_auth_status(request):
        return JSONResponse(content={"error": "Not authenticated"}, status_code=401)
    
    try:
        q = request.query_params.get("q")
        tags = parse_tags(q)
        return JSONResponse(content={"tags": tags}, status_code=200)
    except Exception as e:
        logging.error(f"Error in get_tags: {e}")
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
@app.post("/upload_video")
async def upload_video(
    req: Request,
    video: UploadFile = File(...),
    title: str = Form(""),
    description: str = Form(""),
    tags: str = Form(""),
    privacy_status: str = Form("")
):
    if not check_auth_status(req):
        return JSONResponse(content={"error": "Not authenticated"}, status_code=401)

    try:
        credentials = req.session.get("credentials")

        if not video:
            return JSONResponse(content={"error": "No video file"}, status_code=400)
        
        expiry_raw = credentials.get("expiry")
        expiry = datetime.fromisoformat(expiry_raw) if expiry_raw else None

        upload_credentials = Credentials(
            token=credentials.get("token"),
            refresh_token=credentials.get("refresh_token"),
            token_uri=credentials.get("token_uri"),
            client_id=credentials.get("client_id"),
            client_secret=credentials.get("client_secret"),
            scopes=credentials.get("scopes"),
            expiry=expiry
        )

        youtube_client = build("youtube", "v3", credentials=upload_credentials)

        video_data = await video.read()
        media = MediaIoBaseUpload(io.BytesIO(video_data), mimetype="video/mp4", resumable=True)

        tag_list = [tag.strip() for tag in tags.split(",") if tag.strip()]

        upload_request_debug = {
            "part": "snippet,status",
            "body": {
                "snippet": {
                    "title": title,
                    "description": description,
                    "tags": tag_list,
                    "categoryId": "10",
                },
                "status": {
                    "privacyStatus": "private" if privacy_status == "true" else "public"
                }
            },
            "media_body": "<video>"
        }

        upload_request = youtube_client.videos().insert(
            part="snippet,status",
            body={
                "snippet": {
                    "title": title,
                    "description": description,
                    "tags": tag_list,
                    "categoryId": "10",
                },
                "status": {
                    "privacyStatus": "private"
                }
            },
            media_body=media
        )

        logging.debug(f"Privacy status: {privacy_status}\n")
        logging.debug(f"Upload request: {upload_request_debug}\n")

        res = upload_request.execute()

        return JSONResponse(
            content={
                "message": "Video uploaded successfully",
                "video_id": res.get("id"),
                "response": res,
            },
            status_code=200,
        )

    except Exception as e:
        logging.error(f"Error uploading video: {e}")
        return JSONResponse(content={"error": str(e)}, status_code=500)
    