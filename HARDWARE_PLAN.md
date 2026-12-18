# HARDWARE_PLAN.md — Proyecto 5.4

## Afirmación de localidad
Enfoque **local-first / offline-capable** (no «100% privado»): opera con folios sintéticos (`REG-101` a `REG-103`) sin requerir red para consultar o validar reglas.

## Perfil real de máquina
- Equipo: MacBook Pro (`MacBookPro13,3`)
- CPU: Quad-Core Intel Core i7 a 2.6 GHz
- RAM: 16 GB
- GPU: Intel HD Graphics 530 (1,536 MB VRAM dinámica) + AMD Radeon Pro 450 (2 GB VRAM dedicada)
- NPU: No disponible
- macOS: 15.7.5 (Build 24G624)
- Espacio libre de referencia: ~15 Gi

## Memoria y modelo
- Fórmula del curso: GB = parámetros × bits ÷ (8 × 10⁹) (sin caché de contexto ni margen del sistema).
- Modelo objetivo: `Qwen/Qwen3-0.6B` en **INT4** (elegido por ser compacto frente a los ~15 Gi libres y sin NPU).
- Alternativa en la nube: si se requiere un modelo grande (7B–8B) o runtime nativo con aceleración dedicada, documentar latencia y mover inferencia pesada a una instancia con VRAM suficiente.
