from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, Ping
from datetime import datetime, timezone

app = FastAPI(title="Blip-Bloup")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

@app.get("/")
def root():
    return {"stauts" :"ok"}

@app.post("/ping")
def ping(request:Request):
    session = SessionLocal()
    try: 
        ip = request.client.host
        ts = datetime.now(timezone.utc)
        entry = Ping(ip_address=ip, time_stamp=ts)
        session.add(entry)
        session.commit()
        session.close()
        return {
            "ip_address": ip,
            "timestamp": ts.isoformat()
            }
    finally:
        session.close()