"""
Generar datos de ejemplo y prueba todos los endpoints
"""

import requests
import random
import time
from datetime import datetime

BASE_URL = "http://localhost:8000"
USER_ID = "juana_test"
WALLET_ADDRESS = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"  # Ejemplo

def print_response(title, response):
    """Pretty print de respuesta"""
    print(f"\n{'='*60}")
    print(f"✅ {title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

def test_health():
    """Test 1: Health check"""
    response = requests.get(f"{BASE_URL}/")
    print_response("Health Check", response)
    return response.status_code == 200

def test_register_sales():
    """Test 2: Registrar múltiples ventas"""
    print(f"\n{'='*60}")
    print("📝 Registrando 20 ventas...")
    print(f"{'='*60}")
    
    for i in range(20):
        # Generar venta realista
        amount = round(random.uniform(10, 50), 2)
        method = random.choice(["cash", "cash", "cash", "yape"])  # 75% cash, 25% yape
        
        payload = {
            "user_id": USER_ID,
            "amount": amount,
            "method": method
        }
        
        response = requests.post(f"{BASE_URL}/api/register-sale", json=payload)
        
        if response.status_code == 200:
            print(f"  Venta {i+1}: S/ {amount} ({method}) ✅")
        else:
            print(f"  Venta {i+1}: ERROR ❌")
        
        # Pequeño delay para simular tiempo real
        time.sleep(0.1)
    
    print("\n 20 ventas registradas")
    return True

def test_get_score():
    """Test 3: Obtener score calculado"""
    response = requests.get(f"{BASE_URL}/api/score/{USER_ID}")
    print_response("Score Calculado", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n SCORE: {data['score']}/1000")
        print(f"Fraude Risk: {data['fraud_risk']:.2%}")
        print(f"Total ventas: {data['total_sales']}")
        print(f"Promedio: S/ {data['avg_amount']:.2f}")
        print(f"Ratio Yape: {data['yape_ratio']:.0%}")
        return True
    return False

def test_get_sales():
    """Test 4: Ver historial de ventas"""
    response = requests.get(f"{BASE_URL}/api/sales/{USER_ID}")
    
    if response.status_code == 200:
        sales = response.json()
        print(f"\n{'='*60}")
        print(f"Historial de Ventas ({len(sales)} ventas)")
        print(f"{'='*60}")
        
        # Mostrar últimas 5
        for sale in sales[-5:]:
            print(f"  {sale['timestamp'][:19]} - S/ {sale['amount']} ({sale['method']})")
        
        return True
    return False

def test_publish_onchain():
    """Test 5: Publicar score on-chain"""
    print(f"\n{'='*60}")
    print("Publicando score on-chain...")
    print(f"{'='*60}")
    print("IMPORTANTE: Este test requiere:")
    print("1. CONTRACT_ADDRESS configurado en .env")
    print("2. PRIVATE_KEY configurado en .env")
    print("3. ETH testnet en tu wallet")
    print()
    
    proceed = input("¿Continuar con publicación on-chain? (y/n): ")
    
    if proceed.lower() != 'y':
        print("⏭️  Saltando publicación on-chain")
        return True
    
    payload = {
        "user_id": USER_ID,
        "wallet_address": WALLET_ADDRESS
    }
    
    response = requests.post(f"{BASE_URL}/api/publish-score", json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print("\nScore publicado on-chain!")
        print(f"TX Hash: {data['tx_hash']}")
        print(f"Explorer: {data['explorer_url']}")
        return True
    else:
        print(f"\n❌ Error: {response.text}")
        return False

def test_get_onchain_score():
    """Test 6: Leer score desde blockchain"""
    print(f"\n{'='*60}")
    print("Leyendo score desde blockchain...")
    print(f"{'='*60}")
    
    response = requests.get(f"{BASE_URL}/api/onchain-score/{WALLET_ADDRESS}")
    
    if response.status_code == 200:
        print_response("Score On-Chain", response)
        return True
    else:
        print(f"Score no encontrado on-chain (necesitas publicar primero)")
        return False

def test_check_loan():
    """Test 7: Verificar elegibilidad préstamo"""
    response = requests.get(f"{BASE_URL}/api/check-loan/{WALLET_ADDRESS}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n{'='*60}")
        print("Elegibilidad de Préstamo")
        print(f"{'='*60}")
        print(f"Score: {data['score']}")
        print(f"Elegible: {'SÍ ' if data['eligible'] else 'NO ❌'}")
        print(f"Monto máximo: S/ {data['max_amount']}")
        print(f"Mensaje: {data['message']}")
        return True
    else:
        print(f"Error verificando préstamo")
        return False

def run_all_tests():
    """Ejecutar todos los tests en orden"""
    print("\n" + "="*60)
    print("TRUSTCHAIN AI - TEST SUITE")
    print("="*60)
    
    tests = [
        ("Health Check", test_health),
        ("Registrar Ventas", test_register_sales),
        ("Calcular Score", test_get_score),
        ("Ver Historial", test_get_sales),
        ("Publicar On-Chain", test_publish_onchain),
        ("Leer On-Chain", test_get_onchain_score),
        ("Check Préstamo", test_check_loan),
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n Error en {name}: {str(e)}")
            results.append((name, False))
    
    # Resumen
    print("\n" + "="*60)
    print(" RESUMEN")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅" if result else "❌"
        print(f"{status} {name}")
    
    print(f"\nResultado: {passed}/{total} tests pasados")
    
    if passed == total:
        print("\n ¡TODOS LOS TESTS PASARON!")
    else:
        print(f"\n  {total - passed} tests fallaron")

if __name__ == "__main__":
    print("Asegúrate de que el backend esté corriendo en http://localhost:8000")
    input("Presiona Enter para continuar...")
    
    run_all_tests()
