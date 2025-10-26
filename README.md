# Haku-Finance
Sistema de scoring crediticio con IA + blockchain para PYMEs informales en Perú.

## ALGORITMO DE SCORING
### **Entrada:**
- Ventas del usuario (monto, método, timestamp)
- Por implementar: Captura por cámara la caja registradora o cuaderno con comandas.
### **Factores (5):**
1. **Cantidad** (300 pts max): Más ventas = mayor score
2. **Monto promedio** (200 pts max): Tickets altos = mejor
3. **Consistencia** (200 pts max): Poca variación = confiable
4. **Días activos** (150 pts max): Tiempo operando.
5. **Ratio Yape** (150 pts max): Mix óptimo 20-50%
### **Salida:**
- Score: 0-1000.
- Fraud risk: 0-1.
- Métricas adicionales.
### **Elegibilidad Préstamos:**
- 800-1000: S/ 2,000 max.
- 700-799: S/ 1,000 max.
- 600-699: S/ 500 max.
- <600: No califica.
## DETECCIÓN DE FRAUDE
5 reglas automáticas:

1. **Spike anormal**: Venta >3x promedio.
2. **Montos redondos**: >90% terminan en 0.
3. **Timestamps cercanos**: <30 seg entre ventas.
4. **Montos idénticos**: Todas iguales.
5. **Horario sospechoso**: >20% entre 2am-6am.

**Fraud Score > 0.7 = Bloqueo automático**

---
##  SCROLL SEPOLIA
### **Por qué Scroll:**
- Compatible EVM (Solidity estándar)
- **Gas fees bajísimos** (~$0.001 por tx)
- Rápido (2-3 segundos confirmación)
- Testnet gratis y estable
- Explorer robusto: scrollscan.com
### **Smart Contract Funciones:**
**Write (solo oracle)**
**Read (público)**
### **Gas Costs:**
- Deploy: ~1,200,000 gas (~$0.50).
- updateScore: ~50,000 gas (~$0.02).
- Read functions: **GRATIS** (view functions).