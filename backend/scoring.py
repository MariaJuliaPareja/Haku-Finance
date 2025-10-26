"""
Algoritmo de scoring crediticio de Machine Learning
"""

import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict

def calculate_user_score(sales: List) -> Dict:
    """
    Calcular el score crediticio basado en ventas
    Args:
        sales: Lista de objetos Sale del usuario
    Returns:
        Dict con score y métricas
    """
    
    if not sales:
        return {
            'score': 0,
            'metrics': {
                'total_sales': 0,
                'avg_amount': 0,
                'yape_ratio': 0,
                'days_active': 0,
                'consistency': 0
            },
            'message': 'No hay ventas registradas'
        }
    
    # ========== MÉTRICAS ==========
    
    # Total de ventas
    total_sales = len(sales)
    
    # Montos
    amounts = [sale.amount for sale in sales]
    avg_amount = np.mean(amounts)
    std_amount = np.std(amounts) if len(amounts) > 1 else 0
    
    # Ratio Yape/Cash
    yape_sales = len([s for s in sales if s.method == 'yape'])
    yape_ratio = yape_sales / total_sales if total_sales > 0 else 0
    
    # Días activos (últimos 60 días)
    timestamps = [sale.timestamp for sale in sales]
    earliest = min(timestamps)
    latest = max(timestamps)
    days_active = (latest - earliest).days + 1
    
    # Consistencia (inverso del std dev, normalizado)
    consistency = 100 - min(std_amount, 100)
    
    # ========== CALCULAR SCORE ==========
    # Fórmula ponderada (máximo 1000 puntos)
    
    # Factor 1: Cantidad de ventas (max 300 pts)
    score_quantity = min(total_sales * 6, 300)
    
    # Factor 2: Monto promedio (max 200 pts)
    score_amount = min(avg_amount * 2, 200)
    
    # Factor 3: Consistencia (max 200 pts)
    score_consistency = consistency * 2
    
    # Factor 4: Días activos (max 150 pts)
    score_activity = min(days_active * 2.5, 150)
    
    # Factor 5: Ratio Yape (max 150 pts)
    # Bonus por tener mix de Yape y efectivo (más verificable)
    if 0.2 <= yape_ratio <= 0.5:
        score_yape = 150  # Ratio óptimo
    elif 0.1 <= yape_ratio < 0.2 or 0.5 < yape_ratio <= 0.7:
        score_yape = 100  # Ratio aceptable
    else:
        score_yape = 50   # Muy poco o mucho Yape
    
    # Score total
    total_score = int(
        score_quantity +
        score_amount +
        score_consistency +
        score_activity +
        score_yape
    )
    
    # Limitar a 1000
    total_score = min(total_score, 1000)
    
    # ========== MENSAJE PERSONALIZADO ==========
    
    if total_score >= 800:
        message = "¡Excelente! Score muy alto"
    elif total_score >= 700:
        message = "Buen score, calificas para préstamos"
    elif total_score >= 600:
        message = "Score aceptable, montos limitados"
    elif total_score >= 500:
        message = "Necesitas más ventas para mejorar"
    else:
        message = "Score bajo, sigue registrando ventas"
    
    return {
        'score': total_score,
        'metrics': {
            'total_sales': total_sales,
            'avg_amount': round(avg_amount, 2),
            'yape_ratio': round(yape_ratio, 2),
            'days_active': days_active,
            'consistency': round(consistency, 2)
        },
        'breakdown': {
            'quantity_score': int(score_quantity),
            'amount_score': int(score_amount),
            'consistency_score': int(score_consistency),
            'activity_score': int(score_activity),
            'yape_score': int(score_yape)
        },
        'message': message
    }

def detect_fraud(sales: List, score_data: Dict) -> float:
    """
    Detectar patrones de fraude usando heurísticas  
    Args:
        sales: Lista de ventas
        score_data: Dict con métricas calculadas 
    Returns:
        Float entre 0-1 (0 = sin fraude, 1 = fraude seguro)
    """
    
    if not sales or len(sales) < 3:
        return 0.0
    
    fraud_score = 0.0
    
    amounts = [sale.amount for sale in sales]
    timestamps = [sale.timestamp for sale in sales]
    
    # ========== REGLA 1: Spike anormal ==========
    avg_amount = np.mean(amounts)
    max_amount = max(amounts)
    
    if max_amount > avg_amount * 3:
        fraud_score += 0.3
    
    # ========== REGLA 2: Montos perfectamente redondos ==========
    round_amounts = sum(1 for amt in amounts if amt % 10 == 0)
    if round_amounts / len(amounts) > 0.9:  # >90% montos redondos
        fraud_score += 0.2
    
    # ========== REGLA 3: Timestamps muy cercanos ==========
    # Ordenar timestamps
    sorted_times = sorted(timestamps)
    
    # Verificar intervalos entre ventas
    suspicious_intervals = 0
    for i in range(1, len(sorted_times)):
        diff = (sorted_times[i] - sorted_times[i-1]).total_seconds()
        if diff < 30:  # Menos de 30 segundos entre ventas
            suspicious_intervals += 1
    
    if suspicious_intervals > len(sales) * 0.3:  # >30% sospechosos
        fraud_score += 0.3
    
    # ========== REGLA 4: Todos montos idénticos ==========
    if len(set(amounts)) == 1:  # Todos los montos son iguales
        fraud_score += 0.2
    
    # ========== REGLA 5: Actividad antinatural en horarios ==========
    # Ventas a horas improbables (2am - 6am)
    night_sales = sum(
        1 for ts in timestamps 
        if 2 <= ts.hour < 6
    )
    
    if night_sales / len(sales) > 0.2:  # >20% ventas de madrugada
        fraud_score += 0.15
    
    # Limitar a 1.0
    fraud_score = min(fraud_score, 1.0)
    
    return fraud_score
