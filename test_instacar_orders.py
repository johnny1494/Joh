"""
Tests for Instacar Orders System
Pruebas para el Sistema de Órdenes de Instacar
"""

import unittest
from datetime import datetime
from instacar_orders import (
    InstacarOrdersManager, 
    Order, 
    OrderStatus
)


class TestInstacarOrdersManager(unittest.TestCase):
    """Tests para InstacarOrdersManager"""
    
    def setUp(self):
        """Configurar el gestor para cada test"""
        self.manager = InstacarOrdersManager()
    
    def test_buscar_ordenes_shopper(self):
        """Test: Buscar órdenes del shopper Instacar"""
        orders = self.manager.buscar_ordenes_shopper("Instacar")
        self.assertGreater(len(orders), 0, "Debe haber órdenes de Instacar")
        
        # Verificar que todas sean de Instacar
        for order in orders:
            self.assertEqual(order.shopper, "Instacar")
    
    def test_obtener_mas_ordenes(self):
        """Test: Obtener más órdenes disponibles"""
        # Sin límite
        all_orders = self.manager.obtener_mas_ordenes()
        self.assertGreater(len(all_orders), 0, "Debe haber órdenes disponibles")
        
        # Con límite
        limited_orders = self.manager.obtener_mas_ordenes(limit=5)
        self.assertLessEqual(len(limited_orders), 5, "No debe exceder el límite")
        
        # Verificar que todas estén disponibles
        for order in all_orders:
            self.assertEqual(order.status, OrderStatus.AVAILABLE)
    
    def test_ordenes_todo_el_tiempo(self):
        """Test: Obtener todas las órdenes de todo el tiempo"""
        all_time_orders = self.manager.ordenes_todo_el_tiempo()
        self.assertGreater(len(all_time_orders), 0, "Debe haber órdenes históricas")
        
        # Verificar que sea una copia
        original_count = len(self.manager.orders)
        self.assertEqual(len(all_time_orders), original_count)
    
    def test_ordenes_mejor_pagadas(self):
        """Test: Obtener órdenes mejor pagadas"""
        best_paid = self.manager.ordenes_mejor_pagadas()
        self.assertGreater(len(best_paid), 0, "Debe haber órdenes")
        
        # Verificar que estén ordenadas de mayor a menor
        for i in range(len(best_paid) - 1):
            self.assertGreaterEqual(
                best_paid[i].payment, 
                best_paid[i + 1].payment,
                "Deben estar ordenadas de mayor a menor pago"
            )
        
        # Test con pago mínimo
        min_payment = 30.0
        filtered = self.manager.ordenes_mejor_pagadas(min_payment=min_payment)
        for order in filtered:
            self.assertGreaterEqual(
                order.payment, 
                min_payment,
                f"Todas las órdenes deben tener pago >= {min_payment}"
            )
    
    def test_ordenes_multiples_clientes(self):
        """Test: Obtener órdenes con múltiples clientes"""
        # 2 o más clientes (por defecto)
        multi_client = self.manager.ordenes_multiples_clientes()
        for order in multi_client:
            self.assertGreaterEqual(
                order.client_count, 
                2,
                "Debe tener al menos 2 clientes"
            )
        
        # 4 o más clientes
        four_plus = self.manager.ordenes_multiples_clientes(min_clients=4)
        for order in four_plus:
            self.assertGreaterEqual(
                order.client_count, 
                4,
                "Debe tener al menos 4 clientes"
            )
    
    def test_ordenes_varias_tiendas(self):
        """Test: Obtener órdenes agrupadas por tienda"""
        by_store = self.manager.ordenes_varias_tiendas()
        self.assertIsInstance(by_store, dict, "Debe retornar un diccionario")
        self.assertGreater(len(by_store), 0, "Debe haber tiendas")
        
        # Verificar que cada tienda tenga órdenes
        for store, orders in by_store.items():
            self.assertGreater(len(orders), 0, f"{store} debe tener órdenes")
            for order in orders:
                self.assertEqual(order.store, store, "Orden debe ser de la tienda correcta")
    
    def test_order_model(self):
        """Test: Modelo de datos Order"""
        order = Order(
            order_id="TEST001",
            shopper="TestShopper",
            store="TestStore",
            client_count=2,
            payment=25.50,
            created_at=datetime.now(),
            status=OrderStatus.AVAILABLE
        )
        
        self.assertEqual(order.order_id, "TEST001")
        self.assertEqual(order.shopper, "TestShopper")
        self.assertEqual(order.store, "TestStore")
        self.assertEqual(order.client_count, 2)
        self.assertEqual(order.payment, 25.50)
        self.assertEqual(order.status, OrderStatus.AVAILABLE)
        
        # Test __str__ method
        order_str = str(order)
        self.assertIn("TEST001", order_str)
        self.assertIn("$25.50", order_str)
        self.assertIn("TestStore", order_str)


class TestOrderStatus(unittest.TestCase):
    """Tests para OrderStatus enum"""
    
    def test_order_status_values(self):
        """Test: Valores del enum OrderStatus"""
        self.assertEqual(OrderStatus.AVAILABLE.value, "available")
        self.assertEqual(OrderStatus.IN_PROGRESS.value, "in_progress")
        self.assertEqual(OrderStatus.COMPLETED.value, "completed")


class TestIntegration(unittest.TestCase):
    """Tests de integración"""
    
    def test_complete_workflow(self):
        """Test: Flujo completo de uso del sistema"""
        manager = InstacarOrdersManager()
        
        # 1. Buscar órdenes del shopper
        instacar_orders = manager.buscar_ordenes_shopper("Instacar")
        self.assertGreater(len(instacar_orders), 0)
        
        # 2. Obtener más órdenes
        more_orders = manager.obtener_mas_ordenes(limit=5)
        self.assertLessEqual(len(more_orders), 5)
        
        # 3. Órdenes de todo el tiempo
        all_time = manager.ordenes_todo_el_tiempo()
        self.assertGreater(len(all_time), 0)
        
        # 4. Órdenes mejor pagadas
        best_paid = manager.ordenes_mejor_pagadas()
        self.assertEqual(len(best_paid), len(all_time))
        
        # 5. Órdenes múltiples clientes
        multi_client = manager.ordenes_multiples_clientes(min_clients=4)
        for order in multi_client:
            self.assertGreaterEqual(order.client_count, 4)
        
        # 6. Órdenes por tienda
        by_store = manager.ordenes_varias_tiendas()
        self.assertIsInstance(by_store, dict)


if __name__ == '__main__':
    # Ejecutar tests con verbosidad
    unittest.main(verbosity=2)
