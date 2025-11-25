from pydantic import BaseModel

class URLScannerRequest(BaseModel):
    url: str

class URLScannerResponse(BaseModel):
    url: str
    is_phishing: bool
    confidence: float