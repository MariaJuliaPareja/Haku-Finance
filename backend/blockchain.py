"""
Integración con Scroll blockchain
"""

from web3 import Web3
import json
import os
from dotenv import load_dotenv

load_dotenv()

# ========== CONFIGURACIÓN ==========

SCROLL_RPC_URL = os.getenv("SCROLL_RPC_URL", "https://sepolia-rpc.scroll.io/")
CHAIN_ID = int(os.getenv("CHAIN_ID", "534351"))
PRIVATE_KEY = os.getenv("PRIVATE_KEY", "")
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS", "")

# Conectar a Scroll
w3 = Web3(Web3.HTTPProvider(SCROLL_RPC_URL))

# Verificar conexión
if not w3.is_connected():
    print("WARNING: No se pudo conectar a Scroll")
else:
    print(f"Conectado a Scroll Sepolia (Chain ID: {CHAIN_ID})")

# ABI del contrato (se completa después del deploy)
CONTRACT_ABI = [
    {
        "inputs": [
            {"internalType": "address", "name": "user", "type": "address"},
            {"internalType": "uint256", "name": "score", "type": "uint256"},
            {"internalType": "uint256", "name": "totalSales", "type": "uint256"}
        ],
        "name": "updateScore",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "address", "name": "user", "type": "address"}
        ],
        "name": "getScore",
        "outputs": [
            {"internalType": "uint256", "name": "score", "type": "uint256"},
            {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
            {"internalType": "uint256", "name": "totalSales", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "address", "name": "user", "type": "address"}
        ],
        "name": "checkLoanEligibility",
        "outputs": [
            {"internalType": "bool", "name": "eligible", "type": "bool"},
            {"internalType": "uint256", "name": "maxAmount", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "internalType": "address", "name": "user", "type": "address"},
            {"indexed": False, "internalType": "uint256", "name": "score", "type": "uint256"},
            {"indexed": False, "internalType": "uint256", "name": "totalSales", "type": "uint256"},
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"}
        ],
        "name": "ScoreUpdated",
        "type": "event"
    }
]

def get_contract():
    """Obtener instancia del contrato"""
    if not CONTRACT_ADDRESS:
        raise ValueError("CONTRACT_ADDRESS no configurado en .env")
    
    if not Web3.is_checksum_address(CONTRACT_ADDRESS):
        raise ValueError("CONTRACT_ADDRESS no es una dirección válida")
    
    return w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

def get_oracle_account():
    """Obtener cuenta del oracle"""
    if not PRIVATE_KEY:
        raise ValueError("PRIVATE_KEY no configurado en .env")
    
    return w3.eth.account.from_key(PRIVATE_KEY)

def publish_score_to_chain(user_address: str, score: int, total_sales: int) -> str:
    """
    Publica score en la blockchain de Scroll
    
    Args:
        user_address: Dirección Ethereum del usuario
        score: Score crediticio (0-1000)
        total_sales: Número total de ventas
        
    Returns:
        Transaction hash
    """
    
    # Validar que esté configurado
    if not PRIVATE_KEY or not CONTRACT_ADDRESS:
        raise ValueError(
            "Blockchain no configurado. "
            "Necesitas:\n"
            "1. Crear wallet en MetaMask\n"
            "2. Obtener ETH testnet de https://scroll.io/faucet\n"
            "3. Deploy del smart contract\n"
            "4. Configurar PRIVATE_KEY y CONTRACT_ADDRESS en .env"
        )
    
    # Obtener contrato y cuenta
    contract = get_contract()
    oracle = get_oracle_account()
    
    # Validar dirección del usuario
    if not Web3.is_checksum_address(user_address):
        user_address = Web3.to_checksum_address(user_address)
    
    # Construir transacción
    nonce = w3.eth.get_transaction_count(oracle.address)
    
    tx = contract.functions.updateScore(
        user_address,
        score,
        total_sales
    ).build_transaction({
        'from': oracle.address,
        'nonce': nonce,
        'gas': 200000,
        'gasPrice': w3.eth.gas_price,
        'chainId': CHAIN_ID
    })
    
    # Firmar transacción
    signed_tx = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
    
    # Enviar transacción
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
    
    # Esperar confirmación (opcional, comentar para rapidez)
    # w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
    
    return tx_hash.hex()

def get_score_from_chain(user_address: str) -> dict:
    """
    Obtiene score desde la blockchain
    
    Args:
        user_address: Dirección Ethereum del usuario
        
    Returns:
        Dict con score, timestamp y total_sales
    """
    
    if not CONTRACT_ADDRESS:
        raise ValueError("CONTRACT_ADDRESS no configurado")
    
    contract = get_contract()
    
    # Validar dirección
    if not Web3.is_checksum_address(user_address):
        user_address = Web3.to_checksum_address(user_address)
    
    # Llamar función view (no cuesta gas)
    try:
        score, timestamp, total_sales = contract.functions.getScore(user_address).call()
        
        return {
            'score': score,
            'timestamp': timestamp,
            'total_sales': total_sales
        }
    except Exception as e:
        raise ValueError(f"Usuario no encontrado on-chain: {str(e)}")

def check_loan_eligibility(user_address: str) -> dict:
    """
    Verificar elegibilidad para préstamo
    Args:
        user_address: Dirección Ethereum del usuario
    Returns:
        Dict con eligible y max_amount
    """
    
    if not CONTRACT_ADDRESS:
        raise ValueError("CONTRACT_ADDRESS no configurado")
    
    contract = get_contract()
    
    # Validar dirección
    if not Web3.is_checksum_address(user_address):
        user_address = Web3.to_checksum_address(user_address)
    
    # Llamar función view
    eligible, max_amount = contract.functions.checkLoanEligibility(user_address).call()
    
    return {
        'eligible': eligible,
        'max_amount': int(max_amount)
    }

def get_gas_price() -> int:
    """Obtiene gas price actual"""
    return w3.eth.gas_price

def get_balance(address: str) -> float:
    """Obtiene balance de ETH de una dirección"""
    if not Web3.is_checksum_address(address):
        address = Web3.to_checksum_address(address)
    
    balance_wei = w3.eth.get_balance(address)
    balance_eth = w3.from_wei(balance_wei, 'ether')
    
    return float(balance_eth)
