from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.resources.scanner import scanner_routes

app = FastAPI(title="PhishAware Backend", description="This is part of a research on Strategies of " \
"Mitigating Phishing Attacks carreid out by Abdul Kareem Adamu, Tijjani Adam Ahmad, and Abdurrahaman Imran Sabo")

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://phishing-url-detector-client.vercel.app"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(scanner_routes.router)

@app.get("/")
def root():
    return {"message": "Welcome to PhishAware API"}