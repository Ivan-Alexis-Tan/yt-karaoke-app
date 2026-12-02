from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers
from app.routes import (
    yt_api, 
    videos,
    ban, 
    users,
    ban_request,
    history,
)

app = FastAPI()

app.include_router(yt_api.yt_router)
app.include_router(videos.videos_router)
app.include_router(history.history_router)
app.include_router(ban.ban_router)
app.include_router(ban_request.ban_requests)
app.include_router(users.user_router)

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)