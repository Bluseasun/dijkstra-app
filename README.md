# GraphPath: Optimización de Rutas mediante el Algoritmo de Dijkstra Contenerizado

**Proyecto final de la unidad de aprendizaje Cómputo en la Nube / Matemática Algorítmica**  
**Escuela Superior de Física y Matemáticas (ESFM - IPN)**  
**Autor:** Marisol (`Bluseasun`)  

Aplicación web interactiva y responsiva desarrollada en **Python 3.11** y **FastAPI**, empaquetada en un contenedor **Docker** multiplataforma (compatible con arquitectura Apple Silicon ARM64 y servidores x86_64) para ejecución híbrida en **Red Local (LAN)** y **Despliegue en la Nube (Render)**. Permite construir grafos ponderados dinámicamente, calcular rutas óptimas mediante **Dijkstra (Min-Heap)** y contrastar experimentalmente su eficiencia frente al algoritmo de **Bellman-Ford**.

* **Instancia activa en la nube:** [https://graphpath-dijkstra.onrender.com](https://graphpath-dijkstra.onrender.com)[cite: 2]

---

## Arquitectura del Sistema y Esquema de Despliegue

```mermaid
flowchart TD
    subgraph Clientes ["Dispositivos Cliente (Multiplataforma)"]
        Web["Navegador Web Escritorio (macOS / Windows)"]
        Movil["Dispositivo Móvil (iOS Safari / Android Chrome)"]
    end

    subgraph Entornos ["Entornos de Ejecución Híbridos"]
        LAN["Red Local Wi-Fi (LAN)\nhttp://&lt;IP_LOCAL&gt;:8000"]
        Cloud["Nube Pública (Render PaaS)\n[https://graphpath-dijkstra.onrender.com](https://graphpath-dijkstra.onrender.com)"]
    end

    subgraph Contenedor ["Contenedor Docker (python:3.11-slim | Puerto 8000)"]
        FastAPI["Servidor ASGI Uvicorn + FastAPI (app/main.py)"]
        Static["Interfaz Gráfica Vis.js + TailwindCSS (app/static/index.html)"]
        Engine["Motor Algorítmico (app/algorithms.py)\n• Dijkstra O((V+E) log V)\n• Bellman-Ford O(V·E)"]
    end

    Web -->|HTTP / JSON| LAN
    Movil -->|HTTP / JSON| LAN
    Web -->|HTTPS / JSON| Cloud
    Movil -->|HTTPS / JSON| Cloud

    LAN --> FastAPI
    Cloud --> FastAPI
    FastAPI -->|GET /| Static
    FastAPI -->|POST /api/solve| Engine

