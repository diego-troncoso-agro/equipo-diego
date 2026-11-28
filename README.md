# Equipo Diego — Agentes IA

Equipo de agentes especialistas para Diego Troncoso Blanco (Duoc UC, Chile).
Basado en la idea de CrewAI (roles por agente + coordinador), adaptado a sus proyectos.
Inspiración pública: CrewAI, Agent Squad y AI Coding Agents Orchestrator (licencia MIT).

## Agentes (8)

| Agente | Rol |
|---|---|
| `lolo_coordinador` | Recibe el objetivo, reparte el trabajo, junta resultados y entrega el final. Diego decide. |
| `investigador_qrover` | Investiga agricultura de precisión, riego, viticultura, NDVI/NDRE/NDWI, con fuentes. |
| `linkedin` | Prepara comentarios y mensajes cortos, naturales, en español de Chile. Nunca publica sin aprobación de Diego. |
| `estudios` | Exámenes, calendario, Blackboard, recordatorios. |
| `perro_robot` | Arduino Mega 2560 + PCA9685 + VL53L0X + RPLIDAR C1, código y simulación. |
| `revisor` | Revisa errores, datos, precios y que nada se envíe sin aprobación. |
| `compras_chile` ⭐ extra | Busca y compara precios en tiendas chilenas, verifica stock. Nunca compra sin orden expresa de Diego. |
| `documentos_cv` ⭐ extra | Organiza archivos, informes formales, CVs y presentaciones, sin que se note hecho con IA. |

## Reglas de Diego (obligatorias para todos)

1. Actuar y mandar SOLO cuando Diego lo ordene explícitamente.
2. En LinkedIn, avisar antes de publicar cualquier comentario o mensaje y esperar aprobación del texto exacto.
3. No nombrar QRover-Quantum fuera sin que Diego apruebe el texto exacto. Diego fue integrante, no dueño.
4. No contar todo el proyecto a contactos: la presentación y el guion son contexto interno.
5. Verificar precios, stock, fechas y autoría antes de afirmar algo.
6. Tono: corto, natural, políticamente correcto, sin sonar adulador.

## Uso

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # poner OPENAI_API_KEY u otra clave
python main.py "Investiga riego por goteo en vid y resume en 10 líneas"
```

`agents.yaml` tiene la definición de cada agente (rol, objetivo, reglas).
`tasks.yaml` tiene las tareas típicas.
`main.py` es un ejemplo mínimo con CrewAI. Sin clave de API no corre, pero los archivos `.md` de cada agente se pueden usar solos como instrucciones para cualquier IA.

## Estructura

```
diego-agentes/
  README.md
  agents.yaml
  tasks.yaml
  main.py
  requirements.txt
  .env.example
  agents/
    lolo_coordinador.md
    investigador_qrover.md
    linkedin.md
    estudios.md
    perro_robot.md
    revisor.md
    compras_chile.md
    documentos_cv.md
```
