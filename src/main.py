from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging
import random
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Payment Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PaymentRequest(BaseModel):
    amount: float
    currency: str = "USD"
    payment_method: str
    card_number: str = None
    user_email: str

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/process")
async def process_payment(payment: PaymentRequest):
    logger.info(f"Processing payment of {payment.amount} {payment.currency} for {payment.user_email}")
    
    # Simulate payment processing
    time.sleep(0.5)
    
    # Simulate 95% success rate
    if random.random() > 0.05:
        transaction_id = f"TXN-{random.randint(100000, 999999)}"
        logger.info(f"Payment successful: {transaction_id}")
        return {
            "success": True,
            "transaction_id": transaction_id,
            "amount": payment.amount,
            "currency": payment.currency
        }
    else:
        logger.error("Payment failed")
        raise HTTPException(status_code=400, detail="Payment declined")

@app.post("/refund")
async def refund_payment(transaction_id: str, amount: float):
    logger.info(f"Processing refund for {transaction_id}: {amount}")
    return {
        "success": True,
        "refund_id": f"REF-{random.randint(100000, 999999)}",
        "amount": amount
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
