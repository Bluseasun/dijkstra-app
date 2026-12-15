# Manual de Instalación y Operación (`dijkstra-app`)

Este documento detalla los pasos para desplegar, verificar, acceder desde dispositivos móviles en red local (LAN) y administrar el contenedor Docker de **GraphPath**.

---

## 1. Requisitos Previos

* **Sistema operativo:** macOS (Intel o Apple Silicon M1/M2/M3), Linux o Windows 10/11 con terminal compatible.
* **Docker Desktop:** Instalado y en ejecución (`Engine running`).
* **Puerto disponible:** `8000` libre en el equipo anfitrión.

Verifica que Docker funciona correctamente antes de iniciar:

```bash
docker --version
docker ps
