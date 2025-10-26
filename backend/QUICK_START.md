# QUICK START 
Guía ultrarrápida para tener a Haku Financia corriendo en 15 minutos.
## PASO 1: Setup Backend (5 min)
# Instalar dependencias
pip install -r requirements.txt
# Copiar y configurar .env
cp .env.example .env
nano .env  # Solo configurar PRIVATE_KEY por ahora
## PASO 2: Obtener ETH Testnet (5 min)
1. **Instalar MetaMask**: https://metamask.io (2 min)
2. **Agregar Scroll Sepolia** en MetaMask:
   - Network: Scroll Sepolia Testnet
   - RPC: `https://sepolia-rpc.scroll.io/`
   - Chain ID: `534351`
3. **Obtener ETH gratis**: https://scroll.io/faucet (2 min)
   - Pega tu wallet address
   - Recibe ~0.5 ETH testnet
4. **Copiar private key** de MetaMask:
   - Cuenta → Detalles → Mostrar private key
   - Pegar en `.env`: `PRIVATE_KEY=tu_key_aqui`
## PASO 3: Deploy Smart Contract (2 min)
# Instalar Hardhat
npm install
# Deploy
npx hardhat run scripts/deploy.js --network scrollSepolia
Copiará algo así:
CONTRACT_ADDRESS=0xABC123...
Pégalo en `.env`
## PASO 4: Iniciar Backend (1 min)
python main.py
Verás:
Conectado a Scroll Sepolia
INFO: Uvicorn running on http://0.0.0.0:8000
## PASO 5: Test Rápido (2 min)
# En otra terminal
python test_api.py
O manualmente:
# Registrar venta
curl -X POST http://localhost:8000/api/register-sale \
  -H "Content-Type: application/json" \
  -d '{"user_id":"test","amount":15,"method":"cash"}'
# Ver score
curl http://localhost:8000/api/score/test

Backend corriendo en: http://localhost:8000

Docs API: http://localhost:8000/docs

## Si algo falla:

**"No se conecta a Scroll"**
Verifica internet y RPC URL.

**"insufficient funds"**
Necesitas más ETH del faucet.

**"CONTRACT_ADDRESS no configurado"**
Haz deploy del contrato primero.

**"PRIVATE_KEY inválida"**
Asegúrate de copiar completa (64 caracteres hex).

## Próximos Pasos:

1. Lee `README.md` para documentación completa
2. Lee `INTEGRATION.md` para conectar frontend
3. Modifica scoring en `scoring.py`
4. Personaliza smart contract en `contracts/`
