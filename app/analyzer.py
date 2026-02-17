from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


CODE_EXTENSIONS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".go", ".rs", ".rb", ".php", ".kt", ".swift"
}


@dataclass
class CodebaseSummary:
    title: str
    one_page_map: list[str]
    flow: list[str]
    glossary: list[str]


def _iter_relevant_files(base_path: Path) -> Iterable[Path]:
    for path in base_path.rglob("*"):
        if path.is_file() and path.suffix in CODE_EXTENSIONS:
            yield path


def summarize_codebase(base_path: str) -> CodebaseSummary:
    root = Path(base_path).resolve()
    files = list(_iter_relevant_files(root))

    if not files:
        return CodebaseSummary(
            title=f"{root.name} 빠른 이해 지도",
            one_page_map=["코드 파일이 없어 기본 구조만 표시합니다."],
            flow=["요구사항 → 구현 → 검증 흐름을 정의하세요."],
            glossary=["도메인 용어집을 프로젝트에 맞게 추가하세요."],
        )

    top_folders: dict[str, int] = {}
    for f in files:
        rel = f.relative_to(root)
        folder = rel.parts[0] if len(rel.parts) > 1 else "(root)"
        top_folders[folder] = top_folders.get(folder, 0) + 1

    sorted_folders = sorted(top_folders.items(), key=lambda x: x[1], reverse=True)
    one_page_map = [f"{name}: 핵심 코드 {count}개" for name, count in sorted_folders[:8]]

    flow = [
        "Entry Point 확인 (main/app/server) → 요청 라우팅 파악",
        "핵심 도메인 로직(service/usecase/model) 추적",
        "외부 연동(DB/API/Queue) 및 예외 흐름 검토",
    ]

    keywords = {"handler", "service", "repository", "model", "controller", "router", "schema", "client"}
    glossary: list[str] = []
    for file in files[:80]:
        stem = file.stem.lower()
        for word in keywords:
            if word in stem:
                glossary.append(f"{word}: `{file.name}`에서 확인된 책임 용어")

    if not glossary:
        glossary = ["service: 비즈니스 규칙 캡슐화 계층", "repository: 데이터 접근 추상화 계층"]

    return CodebaseSummary(
        title=f"{root.name} 빠른 이해 지도",
        one_page_map=one_page_map,
        flow=flow,
        glossary=sorted(set(glossary))[:10],
    )
