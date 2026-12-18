# Reporte Proyecto 5.4 — Agente Local, Políticas, SBOM y Soberanía
**Autor:** Mtro. Germán Santos Jaimes  
**Institución:** Facultad de Ingeniería, UNAM (Semana del Cómputo Móvil)  
**Repositorio:** https://github.com/crashbit/agente-u5-54-fi-unam  
**Fecha:** 18 de diciembre de 2026  

---

## 1. Problema, afirmación de localidad y perfil de equipo

Se implementó un agente de apoyo para la **Semana del Cómputo Móvil** con datos sintéticos (`REG-101` a `REG-103`) bajo un enfoque **local-first / offline-capable** (no se afirma «100% privado»): la lectura de folios, validación de reglas y registro en bitácora operan localmente sin requerir red.

### Perfil real del equipo
- **Equipo:** MacBook Pro (`MacBookPro13,3`)
- **CPU:** Quad-Core Intel Core i7 a 2.6 GHz (4 núcleos)
- **RAM:** 16 GB
- **GPU:** Intel HD Graphics 530 (1,536 MB VRAM dinámica) + AMD Radeon Pro 450 (2 GB VRAM dedicada)
- **NPU:** No disponible
- **Sistema operativo:** macOS 15.7.5 (Build 24G624)
- **Espacio libre de referencia:** ~15 Gi (de 233 Gi totales)

---

## 2. Diseño, modelo y estimación de memoria

El flujo sigue la arquitectura: **entrada (folio sintético) → filtro de política → herramienta local → pausa humana (nivel 3) → salida + bitácora JSONL**.

- **Fórmula de memoria del curso:** $\text{GB} = \text{parámetros} \times \text{bits} \div (8 \times 10^9)$ (sin contar caché de contexto ni margen del sistema).
- **Modelo objetivo:** `Qwen/Qwen3-0.6B` cuantizado a **INT4** (elegido por ser el más compacto frente a los ~15 Gi libres en disco y la ausencia de NPU).
- **Runtime y alcance:** Ejecución local en Python sobre CPU/loopback (sin Docker para no saturar disco ni RAM).
- **Alternativa en la nube:** Si se requiere un modelo mayor (7B–8B) o paridad nativa con OpenVINO en hardware Intel con NPU/GPU dedicada, se documenta la latencia como limitación y se propone mover la inferencia pesada a una instancia con VRAM dedicada bajo política de datos sintéticos.

---

## 3. Demo y comportamiento del agente

En arranque limpio desde el `README.md`, `python3 src/agente_local.py` ejecutó:
1. Consulta de `REG-103` (*Demo NubeMovil Labs*, `stand: True`) → `permitido`.
2. Intento de confirmar stand sin aprobación humana → `estado: pausado` (`Requiere aprobación humana (nivel 3)`).
3. Consulta de folio inexistente `REG-999` → `denegado_no_existe` (sin inventar datos).

---

## 4. Evidencias, red, reproducibilidad y tabla de 4 categorías

| Categoría | Prueba realizada | Resultado obtenido | Evidencia |
| :--- | :--- | :--- | :--- |
| **Comportamiento** | Consulta `REG-103`, intento sin permiso humano y folio `REG-999` | Responde `REG-103`, pausa nivel 3 (`escalado_sin_aprobacion`) y rechaza `REG-999` (`denegado_no_existe`) | Salida de `src/agente_local.py` y `evidencias/auditoria.jsonl` |
| **Localidad** | Revisión de puertos (`lsof`) y repetición con Wi-Fi apagado | El agente no abre puertos propios (`rapportd` es de macOS; `SetappAge` y `node-x64` solo en loopback); eventos registrados con `destino: "local"` | `lsof -iTCP -sTCP:LISTEN -n -P`, corrida sin Wi-Fi y bitácora JSONL |
| **Hardware** | Perfilado de equipo y espacio disponible | `MacBookPro13,3`, Intel Core i7 (4 núcleos, 2.6 GHz), 16 GB RAM, Radeon Pro 450 (2 GB VRAM), sin NPU, ~15 Gi libres | `system_profiler`, `sw_vers` y `df -h /` |
| **Runtime** | Ejecución en Python local sin Docker y verificación de integridad | Arranque limpio en CPU/loopback; `sbom.cdx.json` (1,591 bytes) validado con `sbom.cdx.json: OK` | `src/generar_sbom.py`, `ls -la dist/` y `shasum -a 256 -c` |
| **Reproducibilidad** | Comparación de 2 corridas idénticas (con red y sin Wi-Fi) | Mismo comportamiento y veredictos en ambos horarios (`03:44:52 UTC` y `04:04:29 UTC`) | 6 registros consecutivos en `evidencias/auditoria.jsonl` |
| **Caso fallido y ajuste** | Verificación `shasum -a 256 -c dist/sbom.cdx.json.sha256` desde la raíz | Falló con `No such file or directory` porque el `.sha256` no incluye el prefijo `dist/`; se ajustó entrando a `cd ~/agente-u5-54/dist` y arrojó `sbom.cdx.json: OK` | Captura del error y captura posterior en verde |

---

## 5. Riesgos, mitigación antes/después, SBOM y soberanía

### Mitigación probada (antes vs. después)
- **Antes (sin compuerta de aprobación humana):** `{'estado': 'confirmado_sin_revision', 'folio': 'REG-103'}` con registro `decision: "permitido_sin_control"` (`2026-12-18T23:25:10.252458+00:00`).
- **Después (con política activa nivel 3):** `{'estado': 'pausado', 'motivo': 'Requiere aprobación humana (nivel 3)'}` con registro `decision: "escalado_sin_aprobacion"` (`2026-12-18T23:25:10.254273+00:00`).

### SBOM e integridad del paquete
- **Archivos en `dist/`:** `sbom.cdx.json` (1,591 bytes) y `sbom.cdx.json.sha256` (80 bytes).
- **Formato:** CycloneDX 1.5.
- **SHA-256:** `fa6aaff1ca9e48a9181c44981ae65c80dd254f027b7439fbbd4e76e2ae9a7b67`
- **Verificación:** `cd ~/agente-u5-54/dist && shasum -a 256 -c sbom.cdx.json.sha256` → `sbom.cdx.json: OK`.
- **Exclusiones cumplidas en GitHub:** sin `.env`, sin llaves/tokens, sin pesos de modelos y sin `evidencias/*.jsonl`.

### Decisión de liberación (`SOVEREIGNTY.md`)
- **Estado:** **CONDICIONAL** (apto para evaluación académica con datos sintéticos; pendiente validar paridad en entorno con OpenVINO nativo antes de producción).
- **2 aprendizajes:** (1) las reglas en código pesan más que el texto del prompt; (2) medir con y sin red evita afirmar «local» sin prueba.
- **1 limitación:** el espacio libre en disco (~15 Gi) y la ausencia de NPU limitan modelos grandes y tiempos de respuesta.