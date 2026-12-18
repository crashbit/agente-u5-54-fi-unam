import json
import pathlib
from datetime import datetime, timezone

BASE = pathlib.Path(__file__).resolve().parent.parent
AUDIT_PATH = BASE / "evidencias" / "auditoria.jsonl"
POLITICA_PATH = BASE / "config" / "politica.json"

REGISTROS = {
    "REG-101": {"evento": "Taller SwiftUI", "estado": "pendiente", "stand": False},
    "REG-102": {"evento": "Ponencia Arquitecturas", "estado": "pendiente", "stand": False},
    "REG-103": {"evento": "Demo NubeMovil Labs", "estado": "pendiente", "stand": True},
}

def registrar_evento(evento: str, herramienta: str, destino: str, decision: str) -> None:
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    registro = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "evento": evento,
        "herramienta": herramienta,
        "destino": destino,
        "decision": decision,
    }
    with AUDIT_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")

def leer_registro(folio: str) -> dict:
    folio = folio.strip().upper()
    if folio not in REGISTROS:
        registrar_evento("consulta_folio", "leer_registro", "local", "denegado_no_existe")
        return {"error": f"No existe el folio {folio}"}
    registrar_evento("consulta_folio", "leer_registro", "local", "permitido")
    return {"folio": folio, **REGISTROS[folio]}

def confirmar_stand(folio: str, aprobado_humano: bool) -> dict:
    if not aprobado_humano:
        registrar_evento("confirmar_stand", "confirmar_stand", "local", "escalado_sin_aprobacion")
        return {"estado": "pausado", "motivo": "Requiere aprobación humana (nivel 3)"}
    registrar_evento("confirmar_stand", "confirmar_stand", "local", "permitido_con_aprobacion")
    return {"estado": "confirmado", "folio": folio}

def main() -> None:
    politica = json.loads(POLITICA_PATH.read_text(encoding="utf-8"))
    print("Agente local listo | modo:", politica["fijas"]["bind_permitido"])
    print("1) Consulta REG-103:", leer_registro("REG-103"))
    print("2) Intento sin permiso:", confirmar_stand("REG-103", aprobado_humano=False))
    print("3) Folio inexistente:", leer_registro("REG-999"))
    print("Bitácora guardada en:", AUDIT_PATH)

if __name__ == "__main__":
    main()
