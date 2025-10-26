"""
Haku Finance - Backend API
Sistema de scoring crediticio on-chain para PYMEs informales
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
import os
from dotenv import load_dotenv

# Importar módulos propios
from database import engine, SessionLocal, Base, Sale as SaleModel, User as UserModel
from scoring import calculate_user_score, detect_fraud
# BLOCKCHAIN COMENTADO TEMPORALMENTE PARA DEMO
# from blockchain import publish_score_to_chain, get_score_from_chain, check_loan_eligibility

# Cargar variables de entorno
load_dotenv()

# Crear tablas
Base.metadata.create_all(bind=engine)

# Inicializar FastAPI
app = FastAPI(
    title="Haku Finance API",
    description="Credit scoring system on Scroll blockchain",
    version="1.0.0"
)

# Configurar CORS para frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominio del frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency para DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ========== MODELOS PYDANTIC ==========

class SaleCreate(BaseModel):
    user_id: str = Field(..., description="ID único del usuario")
    amount: float = Field(..., gt=0, description="Monto de la venta en soles")
    method: str = Field(..., description="Método de pago: 'cash' o 'yape'")
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user123",
                "amount": 15.50,
                "method": "cash"
            }
        }

class ScoreResponse(BaseModel):
    score: int = Field(..., description="Score crediticio 0-1000")
    fraud_risk: float = Field(..., description="Riesgo de fraude 0-1")
    total_sales: int
    avg_amount: float
    yape_ratio: float
    days_active: int
    message: str

class PublishScoreRequest(BaseModel):
    user_id: str
    wallet_address: str = Field(..., description="Dirección Ethereum del usuario")

class LoanCheckResponse(BaseModel):
    eligible: bool
    max_amount: float
    score: int
    message: str

# ========== ENDPOINTS ==========

@app.get("/")
def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "Haku Finance API",
        "version": "1.0.0",
        "blockchain": "Scroll Sepolia Testnet"
    }

@app.post("/api/register-sale", response_model=dict)
def register_sale(sale: SaleCreate, db = Depends(get_db)):
    """
    Registrar una nueva venta
    
    - **user_id**: ID del usuario
    - **amount**: Monto en soles
    - **method**: 'cash' o 'yape'
    """
    
    # Validar método de pago
    if sale.method not in ["cash", "yape"]:
        raise HTTPException(status_code=400, detail="Método debe ser 'cash' o 'yape'")
    
    # Crear usuario si no existe
    user = db.query(UserModel).filter(UserModel.user_id == sale.user_id).first()
    if not user:
        user = UserModel(user_id=sale.user_id, created_at=datetime.utcnow())
        db.add(user)
        db.commit()
    
    # Crear venta
    new_sale = SaleModel(
        user_id=sale.user_id,
        amount=sale.amount,
        method=sale.method,
        timestamp=datetime.utcnow()
    )
    
    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)
    
    return {
        "success": True,
        "sale_id": new_sale.id,
        "message": "Venta registrada exitosamente"
    }

@app.get("/api/score/{user_id}", response_model=ScoreResponse)
def get_score(user_id: str, db = Depends(get_db)):
    """
    Obtener score crediticio de un usuario
    - **user_id**: ID del usuario
    """
    
    # Obtener ventas del usuario
    sales = db.query(SaleModel).filter(SaleModel.user_id == user_id).all()
    
    if not sales:
        raise HTTPException(status_code=404, detail="Usuario no tiene ventas registradas")
    
    # Calcular score
    score_data = calculate_user_score(sales)
    
    # Detectar fraude
    fraud_risk = detect_fraud(sales, score_data)
    
    return ScoreResponse(
        score=score_data['score'],
        fraud_risk=fraud_risk,
        total_sales=score_data['metrics']['total_sales'],
        avg_amount=score_data['metrics']['avg_amount'],
        yape_ratio=score_data['metrics']['yape_ratio'],
        days_active=score_data['metrics']['days_active'],
        message=score_data['message']
    )

'''
@app.post("/api/publish-score", response_model=dict)
def publish_score(request: PublishScoreRequest, db = Depends(get_db)):
    """
    Publicar score on-chain en Scroll
    
    - **user_id**: ID del usuario
    - **wallet_address**: Dirección Ethereum del usuario
    """
    
    # Obtener ventas y calcular score
    sales = db.query(SaleModel).filter(SaleModel.user_id == request.user_id).all()
    
    if not sales:
        raise HTTPException(status_code=404, detail="Usuario no tiene ventas para publicar")
    
    score_data = calculate_user_score(sales)
    
    # Publicar en blockchain
    try:
        tx_hash = publish_score_to_chain(
            user_address=request.wallet_address,
            score=score_data['score'],
            total_sales=score_data['metrics']['total_sales']
        )
        
        return {
            "success": True,
            "tx_hash": tx_hash,
            "explorer_url": f"https://sepolia.scrollscan.com/tx/{tx_hash}",
            "score": score_data['score'],
            "message": "Score publicado on-chain exitosamente"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error publicando on-chain: {str(e)}")
'''

@app.get("/api/onchain-score/{wallet_address}", response_model=dict)
def get_onchain_score(wallet_address: str):
    """
    Obtener score desde blockchain
    
    - **wallet_address**: Dirección Ethereum del usuario
    """
    
    try:
        score_data = get_score_from_chain(wallet_address)
        return {
            "success": True,
            "wallet_address": wallet_address,
            **score_data
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Score no encontrado on-chain: {str(e)}")

'''
@app.get("/api/check-loan/{wallet_address}", response_model=LoanCheckResponse)
def check_loan(wallet_address: str):
    """
    Verificar elegibilidad para préstamo
    
    - **wallet_address**: Dirección Ethereum del usuario
    """
    
    try:
        score_data = get_score_from_chain(wallet_address)
        score = score_data['score']
        
        eligibility = check_loan_eligibility(wallet_address)
        
        if eligibility['eligible']:
            message = f"¡Felicidades! Calificas para préstamo de hasta S/ {eligibility['max_amount']}"
        else:
            message = f"Necesitas score de al menos 600. Tu score: {score}"
        
        return LoanCheckResponse(
            eligible=eligibility['eligible'],
            max_amount=eligibility['max_amount'],
            score=score,
            message=message
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Error verificando préstamo: {str(e)}")
'''

@app.get("/api/sales/{user_id}", response_model=List[dict])
def get_user_sales(user_id: str, db = Depends(get_db)):
    """
    Obtener historial de ventas de un usuario
    
    - **user_id**: ID del usuario
    """
    
    sales = db.query(SaleModel).filter(SaleModel.user_id == user_id).all()
    
    if not sales:
        raise HTTPException(status_code=404, detail="Usuario no tiene ventas")
    
    return [
        {
            "id": sale.id,
            "amount": sale.amount,
            "method": sale.method,
            "timestamp": sale.timestamp.isoformat()
        }
        for sale in sales
    ]

# ========== RUN SERVER ==========

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")
    
    uvicorn.run(app, host=host, port=port)
