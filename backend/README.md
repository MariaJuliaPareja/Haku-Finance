Quick Start
### 1. Instalar dependencias
# Backend Python
pip install -r requirements.txt

# Smart contracts
npm install

### 2. Configurar wallet y obtener ETH testnet

1. **Crear wallet en MetaMask**
   - Instalar MetaMask: https://metamask.io
   - Crear nueva wallet
   - **GUARDAR private key y seed phrase**

2. **Agregar Scroll Sepolia a MetaMask**
   - Network Name: `Scroll Sepolia Testnet`
   - RPC URL: `https://sepolia-rpc.scroll.io/`
   - Chain ID: `534351`
   - Currency: `ETH`
   - Explorer: `https://sepolia.scrollscan.com`

3. **Obtener ETH testnet (GRATIS)**
   - Ve a: https://scroll.io/faucet
   - Pegar tu dirección de wallet.
   - Recibe ~0.5 ETH testnet.
   - Espera 1-2 minutos.

### 3. Configurar variables de entorno
# Copiar ejemplo
cp .env.example .env
# Editar .env
nano .env
Completa:
# Tu private key de MetaMask (SIN el 0x)
PRIVATE_KEY=tu_private_key_aqui

# Tu dirección de wallet
ORACLE_ADDRESS=0xTuDireccionAqui

# Dejar así por ahora
CONTRACT_ADDRESS=

### 4. Deploy del Smart Contract
# Compilar contrato
npx hardhat compile

# Deploy a Scroll Sepolia
npx hardhat run scripts/deploy.js --network scrollSepolia

**Copiará algo así:**
✅ TrustChainScore deployed to: 0xABC123...
CONTRACT_ADDRESS=0xABC123...

**IMPORTANTE:** Copia el `CONTRACT_ADDRESS` y pégalo en tu `.env`

### 5. Correr el backend
# Iniciar API
python main.py

Deberías ver:
Conectado a Scroll Sepolia (Chain ID: 534351)
INFO: Uvicorn running on http://0.0.0.0:8000

**¡Listo!** Backend corriendo en http://localhost:8000


## Documentación API
### Base URL
http://localhost:8000
### Endpoints
#### 1. Registrar venta
http
POST /api/register-sale
Content-Type: application/json

{
  "user_id": "user123",
  "amount": 15.50,
  "method": "cash"
}

**Respuesta:**
json
{
  "success": true,
  "sale_id": 1,
  "message": "Venta registrada exitosamente"
}
#### 2. Obtener score (calculado)
http
GET /api/score/user123

**Respuesta:**
json
{
  "score": 750,
  "fraud_risk": 0.05,
  "total_sales": 15,
  "avg_amount": 120.50,
  "yape_ratio": 0.30,
  "days_active": 25,
  "message": "Buen score, calificas para préstamos"
}

#### 3. Publicar score on-chain
http
POST /api/publish-score
Content-Type: application/json

{
  "user_id": "user123",
  "wallet_address": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
}
**Respuesta:**
{
  "success": true,
  "tx_hash": "0xabc123...",
  "explorer_url": "https://sepolia.scrollscan.com/tx/0xabc123...",
  "score": 750,
  "message": "Score publicado on-chain exitosamente"
}

#### 4. Obtener score desde blockchain
http
GET /api/onchain-score/0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb

**Respuesta:**
json
{
  "success": true,
  "wallet_address": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb",
  "score": 750,
  "timestamp": 1729987200,
  "total_sales": 15
}


#### 5. Verificar elegibilidad para préstamo
http
GET /api/check-loan/0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb

**Respuesta:**
json
{
  "eligible": true,
  "max_amount": 1000,
  "score": 750,
  "message": "¡Felicidades! Calificas para préstamo de hasta S/ 1000"
}

#### 6. Ver historial de ventas
http
GET /api/sales/user123

**Respuesta:**
json
[
  {
    "id": 1,
    "amount": 15.50,
    "method": "cash",
    "timestamp": "2025-10-26T20:30:00"
  },
  {
    "id": 2,
    "amount": 20.00,
    "method": "yape",
    "timestamp": "2025-10-26T21:15:00"
  }
]

## Testing Rápido

### Test 1: Registrar ventas
bash
curl -X POST http://localhost:8000/api/register-sale \
  -H "Content-Type: application/json" \
  -d '{"user_id":"juana123","amount":15,"method":"cash"}'

# Repetir 10 veces con diferentes montos

### Test 2: Ver score
bash
curl http://localhost:8000/api/score/juana123

### Test 3: Publicar on-chain
bash
curl -X POST http://localhost:8000/api/publish-score \
  -H "Content-Type: application/json" \
  -d '{
    "user_id":"juana123",
    "wallet_address":"TU_WALLET_AQUI"
  }'

### Test 4: Ver en blockchain
bash
curl http://localhost:8000/api/onchain-score/TU_WALLET_AQUI

## Troubleshooting

### Error: "No se pudo conectar a Scroll"
- Verifica que tengas internet.
- Prueba otro RPC: `https://scroll-sepolia.blockpi.network/v1/rpc/public`

### Error: "PRIVATE_KEY no configurado"
- Revisa que `.env` tenga tu private key.
- NO incluyas el `0x` al inicio.

### Error: "insufficient funds"
- Necesitas más ETH testnet.
- Ve al faucet: https://scroll.io/faucet

### Error: "CONTRACT_ADDRESS no configurado"
- Primero debes hacer deploy del contrato.
- Copia el address que te da el deploy.
- Pégalo en `.env`.

### Base de datos corrupta
rm trustchain.db
python main.py  # Se creará nueva DB

## Algoritmo de Scoring
El score se calcula con 5 factores:
1. **Cantidad de ventas** (max 300 pts)
   - Más ventas = mayor score
   - 50 ventas ≈ 300 puntos

2. **Monto promedio** (max 200 pts)
   - Tickets más altos = mejor score
   - S/ 100 promedio ≈ 200 puntos

3. **Consistencia** (max 200 pts)
   - Montos similares = más confiable
   - Menos variación = más puntos

4. **Días activos** (max 150 pts)
   - Más tiempo activo = mejor
   - 60 días ≈ 150 puntos

5. **Ratio Yape/Efectivo** (max 150 pts)
   - Mix 20-50% Yape = óptimo (150 pts)
   - Todo efectivo o todo Yape = menos puntos

**Score total: 0-1000**

### Elegibilidad para préstamos:
- **800-1000**: Hasta S/ 2,000
- **700-799**: Hasta S/ 1,000
- **600-699**: Hasta S/ 500
- **<600**: No califica

## Detección de Fraude

Detecta 5 patrones sospechosos:

1. **Spike anormal**: Venta >3x el promedio
2. **Montos redondos**: >90% montos terminan en 0
3. **Timestamps cercanos**: <30 seg entre ventas
4. **Montos idénticos**: Todas las ventas iguales
5. **Horario sospechoso**: >20% ventas 2am-6am

**Fraud score: 0-1**
- 0-0.3: Bajo riesgo 
- 0.3-0.7: Revisión manual 
- 0.7-1.0: Alto riesgo 


## Estructura del Proyecto
trustchain-backend/
├── main.py              # API FastAPI
├── database.py          # Modelos SQLAlchemy
├── scoring.py           # Algoritmo de scoring + fraude
├── blockchain.py        # Integración con Scroll
├── requirements.txt     # Dependencias Python
├── .env.example         # Ejemplo de configuración
├── trustchain.db        # Base de datos SQLite (auto-generado)
├── contracts/
│   └── TrustChainScore.sol  # Smart contract
├── scripts/
│   └── deploy.js        # Script de deployment
├── package.json         # Dependencias Node.js
├── hardhat.config.js    # Configuración Hardhat
└── README.md            # Esta documentación

## 🚢 Deploy a Producción

### Opción 1: Render.com (Gratis)

1. Crear cuenta en https://render.com
2. New > Web Service
3. Conectar este repo
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python main.py`
6. Agregar variables de entorno desde Render dashboard

### Opción 2: Railway.app (Gratis)

1. Crear cuenta en https://railway.app
2. New Project > Deploy from GitHub
3. Agregar variables de entorno
4. Deploy automático

### Opción 3: Fly.io
flyctl launch
flyctl deploy
## 🔗 Links Útiles

- **Scroll Sepolia Faucet**: https://scroll.io/faucet
- **Scroll Sepolia Explorer**: https://sepolia.scrollscan.com
- **Documentación Scroll**: https://docs.scroll.io
- **MetaMask**: https://metamask.io

## 👥 Equipo
- Rasp-Berri - Backend + IA + Blockchain
- Grovi - Pitch Deck + Business
- Theratoffqa - Frontend
- Yulissa - UX/Design

## Licencia
MIT - Open Source

