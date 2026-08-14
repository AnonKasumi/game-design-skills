#!/usr/bin/env python3
"""Create a phase-appropriate Markdown workspace for game design documentation."""
from __future__ import annotations
import argparse
from pathlib import Path

SETS = {
    "concept": ["00_PROJECT_TRUTH.md", "01_CONCEPT_VISION.md", "02_CORE_GAMEPLAY_LOOPS.md", "90_REGISTERS.md"],
    "prototype": ["00_PROJECT_TRUTH.md", "01_CONCEPT_VISION.md", "02_CORE_GAMEPLAY_LOOPS.md", "03_SYSTEM_DESIGN.md", "07_UI_UX.md", "08_TECH_DATA.md", "09_DEVELOPMENT_TASKS.md", "10_ACCEPTANCE_TRACEABILITY.md", "90_REGISTERS.md"],
    "vertical-slice": ["00_PROJECT_TRUTH.md", "01_CONCEPT_VISION.md", "02_CORE_GAMEPLAY_LOOPS.md", "03_SYSTEM_DESIGN.md", "04_NUMBERS_ECONOMY.md", "05_CONTENT_DESIGN.md", "06_LEVEL_MISSION.md", "07_UI_UX.md", "08_TECH_DATA.md", "09_DEVELOPMENT_TASKS.md", "10_ACCEPTANCE_TRACEABILITY.md", "90_REGISTERS.md"],
    "production": ["00_PROJECT_TRUTH.md", "01_CONCEPT_VISION.md", "02_CORE_GAMEPLAY_LOOPS.md", "03_SYSTEM_DESIGN.md", "04_NUMBERS_ECONOMY.md", "05_CONTENT_DESIGN.md", "06_LEVEL_MISSION.md", "07_UI_UX.md", "08_TECH_DATA.md", "09_DEVELOPMENT_TASKS.md", "10_ACCEPTANCE_TRACEABILITY.md", "90_REGISTERS.md"],
    "live": ["00_PROJECT_TRUTH.md", "01_CONCEPT_VISION.md", "02_CORE_GAMEPLAY_LOOPS.md", "03_SYSTEM_DESIGN.md", "04_NUMBERS_ECONOMY.md", "05_CONTENT_DESIGN.md", "06_LEVEL_MISSION.md", "07_UI_UX.md", "08_TECH_DATA.md", "09_DEVELOPMENT_TASKS.md", "10_ACCEPTANCE_TRACEABILITY.md", "11_LIVE_OPERATIONS.md", "90_REGISTERS.md"],
}

TITLES = {
    "00": "Project truth and scope", "01": "Concept and vision", "02": "Core gameplay and loops",
    "03": "System design", "04": "Numbers and economy", "05": "Content design",
    "06": "Level and mission design", "07": "UI/UX requirements", "08": "Technical and data requirements",
    "09": "Development task breakdown", "10": "Acceptance and traceability", "11": "Live operations",
    "90": "Decision, assumption, question, risk, conflict, and change registers",
}

def content(project: str, scale: str, filename: str) -> str:
    prefix = filename.split("_", 1)[0]
    title = TITLES[prefix]
    return f"# {title}\n\n- Project: {project}\n- Phase: {scale}\n- Status: Draft\n- Owner: [TBD]\n- Version: 0.1\n\n## Scope and source IDs\n\n[TBD]\n\n## Confirmed\n\n## Inferred\n\n## To confirm\n\n## Risks and conflicts\n\n## Specification\n\n## Acceptance criteria\n\n"

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--name", required=True)
    parser.add_argument("--scale", choices=SETS, default="prototype")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    created = []
    for filename in SETS[args.scale]:
        path = args.output_dir / filename
        if path.exists():
            continue
        path.write_text(content(args.name, args.scale, filename), encoding="utf-8")
        created.append(filename)
    print(f"Created {len(created)} files in {args.output_dir.resolve()}")
    for filename in created:
        print(filename)

if __name__ == "__main__":
    main()
