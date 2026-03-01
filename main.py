"""
Tools API - 实用工具聚合
"""
from fastapi import FastAPI
import random
import hashlib
import datetime

app = FastAPI(title="Tools API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Tools API", "endpoints": ["/uuid", "/hash", "/timestamp"]}

@app.get("/uuid")
def generate_uuid():
    import uuid
    return {"uuid": str(uuid.uuid4())}

@app.get("/hash")
def hash_text(text: str = "hello"):
    return {"text": text, "md5": hashlib.md5(text.encode()).hexdigest()}

@app.get("/timestamp")
def get_timestamp():
    return {"timestamp": datetime.datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
