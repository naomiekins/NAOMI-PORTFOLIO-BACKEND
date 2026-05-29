from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import profile, metrics, contact

app = FastAPI(
    title="Naomi Msafiri Gabagambi — Portfolio API",
    description="Backend API serving profile data, live model metrics, and contact form.",
    version="1.0.0",
)

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5500",
    "https://your-portfolio.vercel.app",  # <-- replace with your real Vercel URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(profile.router, prefix="/api/profile", tags=["Profile"])
app.include_router(metrics.router, prefix="/api/metrics", tags=["Metrics"])
app.include_router(contact.router, prefix="/api/contact", tags=["Contact"])


@app.get("/", tags=["Health"])
def root():
    return {
        "status": "online",
        "message": "Naomi Msafiri Gabagambi — Portfolio API is running.",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
