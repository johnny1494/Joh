# Joh - Sistema de Órdenes de Instacar Shopper

Sistema para buscar y gestionar órdenes de shoppers de Instacar.

## Características Implementadas

1. ✅ **Buscar órdenes del shopper Instacar** - Búsqueda de órdenes específicas del shopper
2. ✅ **Más órdenes** - Obtener más órdenes disponibles
3. ✅ **Órdenes todo el tiempo** - Ver todas las órdenes históricas
4. ✅ **Órdenes mejor pagadas** - Ordenar órdenes por mejor pago
5. ✅ **Órdenes de múltiples clientes** - Filtrar órdenes de 4+ clientes
6. ✅ **Órdenes de varias tiendas** - Ver órdenes agrupadas por tienda

## Requisitos

- Python 3.7 o superior

## Instalación

```bash
# Clonar el repositorio
git clone https://github.com/johnny1494/Joh.git
cd Joh

# Instalar dependencias (opcional, no hay dependencias externas por ahora)
pip install -r requirements.txt
```

## Uso

Ejecutar el programa principal:

```bash
python instacar_orders.py
```

### Uso Programático

```python
from instacar_orders import InstacarOrdersManager

# Crear gestor de órdenes
manager = InstacarOrdersManager()

# Buscar órdenes del shopper Instacar
ordenes = manager.buscar_ordenes_shopper("Instacar")

# Obtener más órdenes (primeras 5)
mas_ordenes = manager.obtener_mas_ordenes(limit=5)

# Todas las órdenes de todo el tiempo
todas = manager.ordenes_todo_el_tiempo()

# Órdenes mejor pagadas
mejor_pagadas = manager.ordenes_mejor_pagadas()

# Órdenes con múltiples clientes (4+)
multi_cliente = manager.ordenes_multiples_clientes(min_clients=4)

# Órdenes por tienda
por_tienda = manager.ordenes_varias_tiendas()
```

## Funcionalidades

### 1. Buscar Órdenes del Shopper
```python
ordenes = manager.buscar_ordenes_shopper("Instacar")
```

### 2. Obtener Más Órdenes
```python
# Todas las órdenes disponibles
todas = manager.obtener_mas_ordenes()

# Limitar a N órdenes
primeras_5 = manager.obtener_mas_ordenes(limit=5)
```

### 3. Órdenes Todo el Tiempo
```python
historicas = manager.ordenes_todo_el_tiempo()
```

### 4. Órdenes Mejor Pagadas
```python
# Todas ordenadas por pago (mayor a menor)
mejor_pagadas = manager.ordenes_mejor_pagadas()

# Con filtro de pago mínimo
mas_de_30 = manager.ordenes_mejor_pagadas(min_payment=30.0)
```

### 5. Órdenes de Múltiples Clientes
```python
# 2 o más clientes (por defecto)
multiples = manager.ordenes_multiples_clientes()

# 4 o más clientes
cuatro_mas = manager.ordenes_multiples_clientes(min_clients=4)
```

### 6. Órdenes de Varias Tiendas
```python
por_tienda = manager.ordenes_varias_tiendas()
# Retorna: {'Walmart': [order1, order2], 'Costco': [order3], ...}
```

## Estructura del Proyecto

```
Joh/
├── instacar_orders.py    # Módulo principal con toda la funcionalidad
├── requirements.txt      # Dependencias del proyecto
├── README.md            # Este archivo
└── LICENSE              # Licencia del proyecto
```

## Modelo de Datos

### Order
- `order_id`: ID único de la orden
- `shopper`: Nombre del shopper
- `store`: Tienda donde se realiza la compra
- `client_count`: Número de clientes en la orden
- `payment`: Pago por la orden
- `created_at`: Fecha y hora de creación
- `status`: Estado de la orden (available, in_progress, completed)

## Optimizaciones Futuras

6. **Optimizar app**:
   - Integración con API real de Instacar
   - Base de datos para persistencia
   - Cache de órdenes
   - Interfaz web/móvil
   - Notificaciones en tiempo real
   - Filtros avanzados

## Licencia

Ver archivo LICENSE para más detalles.
