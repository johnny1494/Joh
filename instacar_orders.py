"""
Instacar Shopper Orders System
Sistema de Órdenes para Shopper de Instacar

This module provides functionality to:
- Search orders from Instacar shopper
- Display more orders
- Filter orders by time period
- Sort orders by better payment
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional
from enum import Enum


class OrderStatus(Enum):
    """Estado de la orden"""
    AVAILABLE = "available"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


@dataclass
class Order:
    """Modelo de datos para una orden de Instacar"""
    order_id: str
    shopper: str
    store: str
    client_count: int
    payment: float
    created_at: datetime
    status: OrderStatus
    
    def __str__(self):
        return (f"Order #{self.order_id} - ${self.payment:.2f} - "
                f"{self.store} ({self.client_count} clientes) - "
                f"Shopper: {self.shopper} - {self.status.value}")


class InstacarOrdersManager:
    """Gestor de órdenes de Instacar para shoppers"""
    
    def __init__(self):
        self.orders: List[Order] = []
        self._generate_sample_orders()
    
    def _generate_sample_orders(self):
        """Generar órdenes de ejemplo"""
        sample_data = [
            ("001", "Instacar", "Walmart", 1, 15.50, "2026-02-17 10:00:00"),
            ("002", "Instacar", "Costco", 2, 25.75, "2026-02-17 11:30:00"),
            ("003", "Instacar", "Target", 1, 12.25, "2026-02-17 12:15:00"),
            ("004", "Instacar", "Whole Foods", 3, 35.00, "2026-02-17 13:00:00"),
            ("005", "Instacar", "Safeway", 1, 18.50, "2026-02-17 14:30:00"),
            ("006", "Instacar", "Kroger", 4, 42.00, "2026-02-17 15:00:00"),
            ("007", "Instacar", "Trader Joe's", 2, 28.30, "2026-02-17 16:00:00"),
            ("008", "Instacar", "Walmart", 1, 14.00, "2026-02-16 09:00:00"),
            ("009", "Instacar", "Costco", 2, 30.50, "2026-02-16 10:30:00"),
            ("010", "Instacar", "Target", 3, 38.75, "2026-02-15 11:00:00"),
        ]
        
        for order_id, shopper, store, clients, payment, created in sample_data:
            self.orders.append(Order(
                order_id=order_id,
                shopper=shopper,
                store=store,
                client_count=clients,
                payment=payment,
                created_at=datetime.strptime(created, "%Y-%m-%d %H:%M:%S"),
                status=OrderStatus.AVAILABLE
            ))
    
    def buscar_ordenes_shopper(self, shopper_name: str = "Instacar") -> List[Order]:
        """
        Buscar órdenes de un shopper específico
        
        Args:
            shopper_name: Nombre del shopper (por defecto "Instacar")
            
        Returns:
            Lista de órdenes del shopper
        """
        return [order for order in self.orders if order.shopper == shopper_name]
    
    def obtener_mas_ordenes(self, limit: Optional[int] = None) -> List[Order]:
        """
        Obtener más órdenes disponibles
        
        Args:
            limit: Límite de órdenes a devolver (None para todas)
            
        Returns:
            Lista de órdenes disponibles
        """
        available_orders = [
            order for order in self.orders 
            if order.status == OrderStatus.AVAILABLE
        ]
        
        if limit:
            return available_orders[:limit]
        return available_orders
    
    def ordenes_todo_el_tiempo(self) -> List[Order]:
        """
        Obtener todas las órdenes de todo el tiempo
        
        Returns:
            Lista de todas las órdenes
        """
        return self.orders.copy()
    
    def ordenes_mejor_pagadas(self, min_payment: Optional[float] = None) -> List[Order]:
        """
        Obtener órdenes mejor pagadas (ordenadas de mayor a menor pago)
        
        Args:
            min_payment: Pago mínimo para filtrar (opcional)
            
        Returns:
            Lista de órdenes ordenadas por pago descendente
        """
        filtered_orders = self.orders
        
        if min_payment is not None:
            filtered_orders = [
                order for order in self.orders 
                if order.payment >= min_payment
            ]
        
        return sorted(filtered_orders, key=lambda x: x.payment, reverse=True)
    
    def ordenes_multiples_clientes(self, min_clients: int = 2) -> List[Order]:
        """
        Obtener órdenes con múltiples clientes
        
        Args:
            min_clients: Número mínimo de clientes
            
        Returns:
            Lista de órdenes con múltiples clientes
        """
        return [
            order for order in self.orders 
            if order.client_count >= min_clients
        ]
    
    def ordenes_varias_tiendas(self) -> dict:
        """
        Obtener órdenes agrupadas por tienda
        
        Returns:
            Diccionario con tiendas y sus órdenes
        """
        stores = {}
        for order in self.orders:
            if order.store not in stores:
                stores[order.store] = []
            stores[order.store].append(order)
        return stores


def main():
    """Función principal de demostración"""
    print("=" * 70)
    print("Sistema de Órdenes de Instacar Shopper")
    print("=" * 70)
    print()
    
    manager = InstacarOrdersManager()
    
    # 1. Buscar órdenes del shopper Instacar
    print("1. ÓRDENES DEL SHOPPER INSTACAR:")
    print("-" * 70)
    instacar_orders = manager.buscar_ordenes_shopper("Instacar")
    for order in instacar_orders:
        print(f"  {order}")
    print(f"\nTotal: {len(instacar_orders)} órdenes")
    print()
    
    # 2. Más órdenes (mostrar primeras 5)
    print("2. MÁS ÓRDENES DISPONIBLES (primeras 5):")
    print("-" * 70)
    more_orders = manager.obtener_mas_ordenes(limit=5)
    for order in more_orders:
        print(f"  {order}")
    print()
    
    # 3. Órdenes de todo el tiempo
    print("3. ÓRDENES TODO EL TIEMPO:")
    print("-" * 70)
    all_time_orders = manager.ordenes_todo_el_tiempo()
    print(f"Total de órdenes históricas: {len(all_time_orders)}")
    print()
    
    # 4. Órdenes mejor pagadas
    print("4. ÓRDENES MEJOR PAGADAS (Top 5):")
    print("-" * 70)
    best_paid = manager.ordenes_mejor_pagadas()[:5]
    for order in best_paid:
        print(f"  {order}")
    print()
    
    # Extra: Órdenes con múltiples clientes
    print("5. ÓRDENES DE MÚLTIPLES CLIENTES (4+ clientes):")
    print("-" * 70)
    multi_client = manager.ordenes_multiples_clientes(min_clients=4)
    for order in multi_client:
        print(f"  {order}")
    print()
    
    # Extra: Órdenes por tienda
    print("6. ÓRDENES POR TIENDA:")
    print("-" * 70)
    by_store = manager.ordenes_varias_tiendas()
    for store, orders in by_store.items():
        print(f"  {store}: {len(orders)} órdenes")
    print()
    
    # Estadísticas
    print("ESTADÍSTICAS:")
    print("-" * 70)
    total_payment = sum(order.payment for order in all_time_orders)
    avg_payment = total_payment / len(all_time_orders) if all_time_orders else 0
    print(f"  Pago total: ${total_payment:.2f}")
    print(f"  Pago promedio: ${avg_payment:.2f}")
    print(f"  Mejor pago: ${best_paid[0].payment:.2f}")
    print()


if __name__ == "__main__":
    main()
