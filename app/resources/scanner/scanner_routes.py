from fastapi import APIRouter
from app.resources.scanner.scanner_libs import predict_url
from app.resources.scanner.scanner_models import URLScannerResponse, URLScannerRequest

router = APIRouter(prefix="/scan", tags=["Scanner"])

@router.post("/", response_model=URLScannerResponse)
def scan_url(request: URLScannerRequest):
    result = predict_url(request.url)
    confidence = result["confidence"]
    prediction = result["prediction"]

    return {"url": request.url, "is_phishing": prediction, "confidence": confidence}