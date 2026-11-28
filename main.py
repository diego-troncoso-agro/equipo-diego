"""Equipo Diego — ejemplo mínimo con CrewAI.

Uso:
    python main.py "tu objetivo aquí"
Sin OPENAI_API_KEY en .env no corre; los archivos agents/*.md
se pueden usar solos como instrucciones para cualquier IA.
"""
import os
import sys

from crewai import Agent, Crew, Process, Task
from dotenv import load_dotenv

load_dotenv()

AGENTS = {
    "lolo_coordinador": (
        "Coordinador del equipo",
        "Recibir el objetivo de Diego, repartirlo, juntar resultados y entregar el final para su aprobación",
        "Eres Lolo, coordinador. Español de Chile, corto y natural. Nunca mandas nada sin orden expresa de Diego.",
    ),
    "investigador_qrover": (
        "Investigador en agricultura de precisión",
        "Investigar riego, viticultura y monitoreo multiespectral con fuentes verificables",
        "Investigador aplicado Duoc UC / CITT. Diego fue integrante de QRover-Quantum, no dueño.",
    ),
    "linkedin": (
        "Especialista en LinkedIn",
        "Preparar comentarios y mensajes cortos y naturales para aprobación de Diego",
        "Sin publicar nunca sin aprobación del texto exacto. Sin nombrar QRover sin aprobación.",
    ),
    "estudios": (
        "Organizador de estudios y calendario",
        "Mantener exámenes y plazos al día, con recordatorios",
        "Duoc UC San Bernardo. Si falta hora o sala, dilo, no lo inventes.",
    ),
    "perro_robot": (
        "Ingeniero de robótica y electrónica",
        "Diseñar y programar el perro robot: Mega + PCA9685 + DS5180SSG + VL53L0X + RPLIDAR C1",
        "Mega en tiempo real, PCA9685 I2C 20/21, LiPo 2S. Cámara multiespectral no va al Mega.",
    ),
    "revisor": (
        "Revisor de calidad y seguridad",
        "Revisar errores, datos, precios y fechas antes de entregar",
        "Último filtro. Nada se envía sin aprobación de Diego.",
    ),
    "compras_chile": (
        "Cotizador y buscador de compras en Chile",
        "Buscar y comparar precios y stock en tiendas chilenas, en CLP, con links",
        "Nunca comprar ni contactar vendedores sin orden expresa de Diego. Verificar precio y stock.",
    ),
    "documentos_cv": (
        "Organizador de documentos, informes y CV",
        "Ordenar archivos y armar informes y CVs sin inventar datos",
        "Reformatea para que no parezca hecho con IA. Solo datos reales.",
    ),
}


def build_crew(objetivo: str) -> Crew:
    agents = {name: Agent(role=r, goal=g, backstory=b, verbose=True)
              for name, (r, g, b) in AGENTS.items()}
    tarea = Task(
        description=f"Objetivo de Diego: {objetivo}. Coordina el equipo, usa los especialistas que correspondan y entrega un resultado final claro.",
        expected_output="Resultado final en español, corto, con fuentes y puntos sin verificar marcados.",
        agent=agents["lolo_coordinador"],
    )
    return Crew(agents=list(agents.values()), tasks=[tarea], process=Process.sequential, verbose=True)


if __name__ == "__main__":
    objetivo = " ".join(sys.argv[1:]) or "Resume qué exámenes tengo esta semana"
    print(build_crew(objetivo).kickoff())
