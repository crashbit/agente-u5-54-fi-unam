# SOVEREIGNTY.md — Control y liberación

## Datos en tres estados
- En reposo: folios sintéticos y bitácoras sin secretos en disco.
- En tránsito: sin salidas externas durante la prueba sin red.
- En uso: procesamiento local; sin volcar datos sensibles a logs compartidos.

## Política
- Fija (bloqueada): aprobación humana obligatoria antes de confirmar stands o correos; prohibición de exfiltrar datos.
- Ajustable: modelo objetivo, tiempos de espera y rutas locales dentro de rangos permitidos.

## Decisión de liberación
- **CONDICIONAL**: válido para evaluación académica con datos sintéticos; pendiente validar paridad en entorno con OpenVINO nativo antes de producción.
- Aprendizajes (2): reglas en código pesan más que el prompt; probar sin red evita afirmar «local» sin evidencia.
- Limitación (1): ~15 Gi libres y ausencia de NPU restringen modelos grandes y tiempos de respuesta.
