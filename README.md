# Ecommerce Data Pipeline 🚀

Este proyecto es un procesador de eventos de e-commerce diseñado para validar, filtrar y generar métricas de negocio a partir de datos en formato JSON.

## 📁 Estructura del Proyecto y Módulos

El código está organizado de forma modular para asegurar el principio de responsabilidad única:

### 1. `main.py`
Es el punto de entrada principal para demostraciones. Se encarga de cargar los datos brutos desde `data/events.json` y ejecutar el pipeline completo usando parámetros de ejemplo (como filtros por país y fecha).

### 2. `ecommerce/processor.py` (El Orquestador)
Este módulo coordina el flujo de datos. Define la función `get_metrics` que ejecuta secuencialmente:
- **Validación**: Limpieza de datos.
- **Filtrado**: Selección de subconjuntos de interés.
- **Cálculo**: Generación de KPIs.

### 3. `ecommerce/validation.py`
Encargado de la integridad de los datos. Sus funciones principales son:
- Verificar campos obligatorios (`event_id`, `user_id`, `timestamp`).
- Validar tipos de eventos permitidos (`product_view`, `add_to_cart`, `purchase`).
- Asegurar que las compras tengan precios válidos (> 0).
- **Detección de duplicados**: Identifica eventos repetidos basados en el `event_id` para evitar métricas infladas.

### 4. `ecommerce/metrics.py`
Contiene la lógica de negocio. Transforma los eventos limpios en información accionable:
- **Revenue Total**: Suma de precios de compras.
- **Conversión**: Ratio de usuarios que compraron frente a los que solo vieron productos.
- **Top Productos**: Ranking de popularidad basado en visualizaciones.

### 5. `ecommerce/utils.py` y `constants.py`
Módulos de soporte para el manejo consistente de fechas (ISO 8601) y definición de parámetros globales del sistema.

---

## ⚙️ Funcionamiento General

El pipeline sigue un modelo **ETL (Extract, Transform, Load)** simplificado:
1. **Ingesta**: Se reciben los eventos como una lista de diccionarios.
2. **Limpieza**: Se descartan eventos malformados o incompletos.
3. **Transformación**: Se aplican filtros dinámicos (País, Rango de tiempo).
4. **Agregación**: Se realizan cálculos estadísticos sobre los datos filtrados.
5. **Salida**: Se devuelve un objeto JSON estructurado con el resumen de validación y las métricas resultantes.

---

## 📈 ¿Por qué usar Tinybird en lugar de este enfoque?

Aunque esta implementación en Python es funcional para volúmenes pequeños y pruebas técnicas, **Tinybird** es la evolución lógica para un entorno de producción real por las siguientes razones:

### 1. Escalabilidad Masiva
El procesamiento en Python ocurre en memoria RAM. Si intentamos procesar millones de eventos, el script fallará por falta de memoria. Tinybird (basado en ClickHouse) puede procesar miles de millones de filas en milisegundos sin despeinarse.

### 2. Tiempo Real vs Batch
Este script es "batch" (procesa un bloque de datos y termina). Tinybird permite **Streaming Ingestion**: los datos fluyen desde Kafka o HTTP y las métricas se actualizan instantáneamente conforme ocurren las ventas.

### 3. SQL para Complejidad
Cálculos como "Conversion Rate" o "Funnel Analysis" se vuelven complejos de mantener en Python puro. En Tinybird se resuelven con SQL estándar, lo que permite iterar mucho más rápido en la lógica de negocio.

### 4. Infraestructura como Servicio (API de un clic)
Para exponer estos resultados, con Python necesitarías montar un servidor (FastAPI/Flask), gestionar la concurrencia y el despliegue. En Tinybird, conviertes cualquier consulta SQL en un **Endpoint de API escalable** con un solo clic.

### 5. Seguridad y Gobernanza
Tinybird ofrece gestión de tokens, cuotas de consumo y observabilidad nativa, algo que tendrías que programar desde cero en este repositorio.

---


