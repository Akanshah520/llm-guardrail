from fastapi import FastAPI
from pydantic import BaseModel
from app.guardrail import scan_prompt
from app.llm_client import get_llm_response
from app.logging_config import logger

app = FastAPI()

class CheckRequest(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/check")
def check(request: CheckRequest):
    return scan_prompt(request.text)

@app.post("/chat")
def chat(request: CheckRequest):
    guardrail_result = scan_prompt(request.text)

    if not guardrail_result["allowed"]:
        logger.info(f"BLOCKED - reasons: {guardrail_result['scanner_results']}")
        return {
            "allowed": False,
            "response": None,
            "reason": guardrail_result["scanner_results"],
        }

    logger.info("ALLOWED - forwarding to LLM")
    llm_response = get_llm_response(guardrail_result["sanitized_text"])
    return {
        "allowed": True,
        "response": llm_response,
        "reason": None,
    }