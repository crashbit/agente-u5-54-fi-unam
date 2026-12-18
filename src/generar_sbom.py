import hashlib
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
ARCHIVOS = [
    "README.md",
    "env_example",
    "HARDWARE_PLAN.md",
    "SOVEREIGNTY.md",
    "config/politica.json",
    "src/agente_local.py",
]

componentes = []
for rel in ARCHIVOS:
    p = BASE / rel
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    componentes.append({
        "type": "file",
        "name": rel,
        "hashes": [{"alg": "SHA-256", "content": digest}],
    })

sbom = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.5",
    "version": 1,
    "metadata": {"component": {"name": "agente-semana-computo-movil-u5", "version": "1.0.0"}},
    "components": componentes,
}

out_sbom = BASE / "dist" / "sbom.cdx.json"
out_sbom.write_text(json.dumps(sbom, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
sbom_hash = hashlib.sha256(out_sbom.read_bytes()).hexdigest()
(BASE / "dist" / "sbom.cdx.json.sha256").write_text(f"{sbom_hash}  sbom.cdx.json\n", encoding="utf-8")
print("SBOM generado:", out_sbom)
print("SHA-256:", sbom_hash)
