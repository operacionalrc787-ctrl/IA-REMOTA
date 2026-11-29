"""Narrow local OpenAPI tools for project catalog, GitHub research, and static sites."""
from __future__ import annotations

import json
import os
import re
import time
import unicodedata
from pathlib import Path
from typing import Literal
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
SKILLS_ROOT = ROOT / "github-skills"
SKILLS_INDEX = ROOT / "SKILLS_GITHUB.md"
REPOS_CATALOG = ROOT / "REPOS-GITHUB-GRATUITOS.md"
SITES_ROOT = ROOT / "outputs" / "sites"
MAX_FILE_BYTES = 512_000
DECISION_MODEL = "rules-pt-br-v1"
ROUTER_THRESHOLD = 0.55
ROUTER_ROUTES = [
    {
        "name": "research",
        "label": "Pesquisa e análise aprofundada",
        "model_id": "gemma4:e4b",
        "condition": (
            "The latest user request needs current or source-based research, asks to investigate or compare a topic, "
            "or needs a careful multi-step analysis with evidence."
        ),
    },
    {
        "name": "coding",
        "label": "Programação e análise técnica",
        "model_id": "qwen3:4b",
        "condition": (
            "The latest user request asks to write, fix, explain, review, refactor, or test software code, "
            "scripts, APIs, configuration, or technical system behavior."
        ),
    },
    {
        "name": "quick",
        "label": "Tarefa rápida",
        "model_id": "gemma4:e4b",
        "condition": (
            "The latest user request asks for a short direct answer, a small rewrite or translation, "
            "simple formatting, or a straightforward task that does not need sources or multi-step reasoning."
        ),
    },
]
_CACHE: dict[str, tuple[float, object]] = {}

app = FastAPI(
    title="Agenda IA - Ferramentas locais",
    description=(
        "Acesso limitado ao catálogo local de skills/repositorios, pesquisa publica "
        "do GitHub e criação de sites estáticos em outputs/sites. Sem shell e sem leitura geral do disco."
    ),
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8080",
        "http://localhost:8080",
        "http://127.0.0.1:8766",
        "http://localhost:8766",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


class CatalogSearch(BaseModel):
    query: str = Field(min_length=2, max_length=120, description="Termos para buscar skills e entradas do catálogo de repositorios")
    limit: int = Field(default=8, ge=1, le=20)


class GitHubSearch(BaseModel):
    query: str = Field(min_length=2, max_length=120, description="Consulta de repositórios públicos do GitHub")
    limit: int = Field(default=10, ge=1, le=30)
    sort: Literal["stars", "updated", "forks"] = "stars"
    include_most_commented_issue: bool = True


class SiteCreate(BaseModel):
    name: str = Field(min_length=2, max_length=64)
    description: str = Field(default="", max_length=500)
    html: str = Field(min_length=1, max_length=MAX_FILE_BYTES)
    css: str = Field(default="", max_length=MAX_FILE_BYTES)
    javascript: str = Field(default="", max_length=MAX_FILE_BYTES)
    readme: str = Field(default="", max_length=50_000)


class SiteFileUpdate(BaseModel):
    content: str = Field(min_length=0, max_length=MAX_FILE_BYTES)


class DecisionQuestion(BaseModel):
    type: Literal["predicate"]
    name: str = Field(min_length=1, max_length=64)
    instructions: str = Field(min_length=1, max_length=2_000)


class DecisionsRequest(BaseModel):
    model: str = Field(min_length=1, max_length=128)
    input: str = Field(min_length=1, max_length=12_000)
    questions: list[DecisionQuestion] = Field(min_length=1, max_length=12)


class RoutingPreview(BaseModel):
    query: str = Field(min_length=2, max_length=4_000)
    model: str = Field(default=DECISION_MODEL, min_length=1, max_length=128)


def _safe_read(path: Path, max_chars: int = 60_000) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")[:max_chars]
    except OSError as exc:
        raise HTTPException(status_code=500, detail=f"Nao foi possivel ler o arquivo do catalogo: {exc}") from exc


def _skill_records() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    if not SKILLS_ROOT.is_dir():
        return records
    for folder in SKILLS_ROOT.iterdir():
        skill_file = folder / "SKILL.md"
        if not folder.is_dir() or not skill_file.is_file():
            continue
        text = _safe_read(skill_file, 8_000)
        name_match = re.search(r"(?m)^name:\s*(.+?)\s*$", text)
        description_match = re.search(r"(?m)^description:\s*(.+?)\s*$", text)
        records.append({
            "name": (name_match.group(1).strip(" '\"") if name_match else folder.name),
            "description": (description_match.group(1).strip(" '\"") if description_match else ""),
            "folder": folder.name,
            "path": f"github-skills/{folder.name}/SKILL.md",
            "text": text,
        })
    return records


def _score(text: str, terms: list[str]) -> int:
    normalized = text.casefold()
    return sum(normalized.count(term) for term in terms if term)


@app.get("/health", tags=["Status"], description="Verifica se as ferramentas locais do projeto estao respondendo.")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "agenda-ia-local-tools"}


def _plain_text(value: str) -> str:
    value = re.sub(r"<[^>]*>", " ", value or "")
    folded = unicodedata.normalize("NFKD", value.casefold())
    return " ".join("".join(char for char in folded if not unicodedata.combining(char)).split())


_RESEARCH_TERMS = re.compile(
    r"\b(pesquis\w*|busc\w*|investig\w*|consult\w*|procure\w*|fontes?\w*|"
    r"estudos?\w*|artigos?\w*|referencias?\w*|citacoes?\w*|atualizad\w*|recent\w*|"
    r"compar\w*|levantamento|evidencias?|research\w*|search\w*|"
    r"sources?\w*|investigat\w*|latest|current|evidence|citations?)\b"
)
_CODE_TERMS = re.compile(
    r"\b(codigo\w*|program\w*|software|script\w*|api\w*|bug\w*|erros?\w*|"
    r"falhas?\w*|corrij\w*|corrig\w*|consert\w*|depur\w*|debug\w*|refator\w*|"
    r"implemen\w*|compil\w*|executavel\w*|python|powershell|javascript|typescript|"
    r"html|css|build|fix\w*|debug\w*|refactor\w*|implement\w*|programming)\b"
)
_CODE_ACTIONS = re.compile(
    r"\b(corrij\w*|corrig\w*|consert\w*|implemen\w*|refator\w*|crie\w*|escrev\w*|"
    r"altere\w*|atualize\w*|fix\w*|write\w*|build\w*|implement\w*|refactor\w*)\b"
)


def _question_kind(question: DecisionQuestion) -> str | None:
    label = _plain_text(f"{question.name} {question.instructions}")
    if "research" in label or "source-based" in label or "fontes" in label or "evidence" in label:
        return "research"
    if "coding" in label or "software code" in label or "programacao" in label:
        return "coding"
    if "quick" in label or "short direct answer" in label or "resposta direta curta" in label:
        return "quick"
    return None


def _get_decision_scores(body: DecisionsRequest) -> dict[str, float]:
    """Classify obvious Portuguese/English intents without an extra LLM call."""
    names = [question.name for question in body.questions]
    if len(names) != len(set(names)):
        raise HTTPException(status_code=400, detail="Os nomes das condições precisam ser únicos.")

    text = _plain_text(body.input)
    research = bool(_RESEARCH_TERMS.search(text))
    coding = bool(_CODE_TERMS.search(text))
    if research and coding and _CODE_ACTIONS.search(text):
        category = "coding"
    elif research:
        category = "research"
    elif coding:
        category = "coding"
    elif len(text) <= 240:
        category = "quick"
    else:
        category = None

    return {
        question.name: (0.92 if _question_kind(question) == category else 0.06)
        for question in body.questions
    }


def _decisions_response(body: DecisionsRequest) -> dict[str, object]:
    scores = _get_decision_scores(body)
    return {
        "answers": [
            {"name": name, "type": "predicate", "probability": scores[name]}
            for name in scores
        ]
    }


@app.post("/decisions", include_in_schema=False)
def open_webui_decisions(body: DecisionsRequest) -> dict[str, object]:
    """Private local Decisions API used by Open WebUI's native Router Models."""
    return _decisions_response(body)


@app.get("/routing/health", tags=["Roteamento de modelos"], description="Confirme que o serviço local de classificação está pronto para o roteador do Open WebUI.")
def routing_health() -> dict[str, str]:
    return {"status": "ok", "classifier": "local-rules", "model": DECISION_MODEL}


@app.post("/routing/preview", tags=["Roteamento de modelos"], description="Teste qual modelo seria escolhido para uma solicitação. A classificação usa somente o Ollama local e não executa ferramentas.")
def preview_model_route(body: RoutingPreview) -> dict[str, object]:
    questions = [
        DecisionQuestion(type="predicate", name=route["name"], instructions=route["condition"])
        for route in ROUTER_ROUTES
    ]
    scores = _get_decision_scores(
        DecisionsRequest(model=body.model, input=body.query, questions=questions)
    )
    best = max(ROUTER_ROUTES, key=lambda route: scores[route["name"]])
    selected = best if scores[best["name"]] >= ROUTER_THRESHOLD else None
    return {
        "query": body.query,
        "selected_route": selected["name"] if selected else "default",
        "selected_label": selected["label"] if selected else "Padrão",
        "model_id": selected["model_id"] if selected else "gemma4:e4b",
        "confidence": scores[best["name"]],
        "used_fallback": selected is None,
        "threshold": ROUTER_THRESHOLD,
        "scores": scores,
    }


@app.post("/project/search", tags=["Skills e catálogo"], description="Pesquise sob demanda todas as skills locais e as referências do catálogo de repositórios. Use antes de responder a pedidos técnicos do projeto; não envie o catálogo inteiro ao modelo.")
def search_project_catalog(body: CatalogSearch) -> dict[str, object]:
    terms = [term.casefold() for term in re.findall(r"[\w-]+", body.query) if len(term) > 1]
    skills = []
    for item in _skill_records():
        score = _score(item["name"] + " " + item["description"] + " " + item["text"], terms)
        if score:
            skills.append({key: item[key] for key in ("name", "description", "path") } | {"match_score": score})
    skills.sort(key=lambda item: (-item["match_score"], item["name"].casefold()))

    repositories = []
    if REPOS_CATALOG.is_file():
        for line in _safe_read(REPOS_CATALOG, 1_500_000).splitlines():
            if not line.startswith("|") or "github.com/" not in line:
                continue
            score = _score(line, terms)
            if score:
                repositories.append({"entry": line.strip(), "match_score": score})
        repositories.sort(key=lambda item: -item["match_score"])

    return {
        "query": body.query,
        "skills_total": len(_skill_records()),
        "repositories_catalog_path": "REPOS-GITHUB-GRATUITOS.md",
        "skills": skills[:body.limit],
        "repositories": repositories[:body.limit],
        "note": "O catalogo contem referencias e metadados; as fontes dos agentes listados em AGENTES-GITHUB.md estao em work/agents/github e nao sao executadas por esta ferramenta.",
    }


@app.get("/project/skills/{name}", tags=["Skills e catálogo"], description="Leia o playbook completo de uma skill local pelo nome exato retornado por /project/search.")
def read_project_skill(name: str) -> dict[str, str]:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}", name):
        raise HTTPException(status_code=400, detail="Nome de skill invalido.")
    path = (SKILLS_ROOT / name / "SKILL.md").resolve()
    if SKILLS_ROOT.resolve() not in path.parents or not path.is_file():
        raise HTTPException(status_code=404, detail="Skill nao encontrada no catalogo local.")
    return {"name": name, "path": f"github-skills/{name}/SKILL.md", "content": _safe_read(path)}


@app.get("/project/repositories", tags=["Skills e catálogo"], description="Encontre entradas relevantes no catálogo REPOS-GITHUB-GRATUITOS.md local.")
def read_repository_catalog(query: str = Query(min_length=2, max_length=120), limit: int = Query(default=10, ge=1, le=30)) -> dict[str, object]:
    if not REPOS_CATALOG.is_file():
        raise HTTPException(status_code=404, detail="Catalogo local de repositorios ausente.")
    terms = [term.casefold() for term in re.findall(r"[\w-]+", query) if len(term) > 1]
    matches = []
    for line in _safe_read(REPOS_CATALOG, 1_500_000).splitlines():
        if line.startswith("|") and "github.com/" in line:
            score = _score(line, terms)
            if score:
                matches.append({"entry": line.strip(), "match_score": score})
    matches.sort(key=lambda item: -item["match_score"])
    return {"query": query, "matches": matches[:limit], "catalog_path": "REPOS-GITHUB-GRATUITOS.md"}


def _github_get(uri: str) -> dict[str, object]:
    now = time.monotonic()
    cached = _CACHE.get(uri)
    if cached and now - cached[0] < 900:
        return cached[1]  # type: ignore[return-value]
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AgendaIA-Local-GitHub-Research",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(uri, headers=headers, method="GET")
    try:
        with urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        if exc.code in (403, 429):
            reset = exc.headers.get("X-RateLimit-Reset", "")
            raise HTTPException(status_code=429, detail=f"Limite da API GitHub atingido; tente apos o reset UTC {reset}.") from exc
        raise HTTPException(status_code=502, detail=f"GitHub API respondeu HTTP {exc.code}.") from exc
    except (URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=502, detail=f"Falha ao consultar a API publica do GitHub: {exc}") from exc
    _CACHE[uri] = (now, payload)
    return payload


@app.post("/github/repositories/search", tags=["GitHub"], description="Pesquise repositórios públicos pela API REST do GitHub e compare estrelas, forks, licença e atualização. Não clona nem executa código. A issue mais comentada é uma métrica separada.")
def search_github_repositories(body: GitHubSearch) -> dict[str, object]:
    uri = "https://api.github.com/search/repositories?" + urlencode({
        "q": body.query,
        "sort": body.sort,
        "order": "desc",
        "per_page": body.limit,
    })
    payload = _github_get(uri)
    repos = []
    for repo in payload.get("items", []):
        license_data = repo.get("license") or {}
        repos.append({
            "name": repo.get("full_name"),
            "url": repo.get("html_url"),
            "description": repo.get("description"),
            "stars": repo.get("stargazers_count", 0),
            "forks": repo.get("forks_count", 0),
            "open_issues_including_pull_requests": repo.get("open_issues_count", 0),
            "license_spdx": license_data.get("spdx_id") or "NOASSERTION",
            "pushed_at": repo.get("pushed_at"),
            "archived": repo.get("archived", False),
            "default_branch": repo.get("default_branch"),
        })

    if body.include_most_commented_issue:
        for repo in repos[:5]:
            issue_uri = "https://api.github.com/search/issues?" + urlencode({
                "q": f"repo:{repo['name']} is:issue",
                "sort": "comments",
                "order": "desc",
                "per_page": 1,
            })
            try:
                issue_payload = _github_get(issue_uri)
                issues = issue_payload.get("items", [])
                issue = issues[0] if issues else None
                repo["most_commented_issue"] = ({
                    "title": issue.get("title"),
                    "comments": issue.get("comments", 0),
                    "url": issue.get("html_url"),
                } if issue else None)
            except HTTPException as exc:
                repo["issue_lookup_error"] = exc.detail

    return {
        "query": body.query,
        "total_count": payload.get("total_count", 0),
        "repositories": repos,
        "metric_note": "Stars sao um sinal de popularidade. Comentarios referem-se a issue mais comentada retornada, nao a soma de comentarios do repositorio.",
        "license_note": "NOASSERTION nao significa permissao de uso; confira a licenca no repositorio antes de incorporar codigo.",
    }


def _slug(name: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()
    value = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    if not value or len(value) > 48:
        raise HTTPException(status_code=400, detail="Nome deve produzir um slug de 1 a 48 caracteres ASCII.")
    return value


def _site_dir(slug: str) -> Path:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise HTTPException(status_code=400, detail="Slug de site invalido.")
    base = SITES_ROOT.resolve()
    target = (SITES_ROOT / slug).resolve()
    if base not in target.parents:
        raise HTTPException(status_code=400, detail="Caminho de site fora da pasta permitida.")
    return target


@app.post("/sites", tags=["Criação de sites"], description="Crie um site estático local em outputs/sites/<slug> (HTML, CSS, JavaScript e README), sem acesso geral ao disco ou execução no servidor. Retorna a URL de preview.")
def create_site(body: SiteCreate) -> dict[str, str]:
    slug = _slug(body.name)
    target = _site_dir(slug)
    if target.exists():
        raise HTTPException(status_code=409, detail=f"O site '{slug}' ja existe. Escolha outro nome para preservar os arquivos existentes.")
    files = {
        "index.html": body.html,
        "styles.css": body.css,
        "script.js": body.javascript,
        "README.md": body.readme or (f"# {body.name}\n\n{body.description}\n"),
    }
    if sum(len(content.encode("utf-8")) for content in files.values()) > 1_000_000:
        raise HTTPException(status_code=413, detail="O projeto ultrapassou o limite de 1 MB.")
    target.mkdir(parents=True, exist_ok=False)
    try:
        for filename, content in files.items():
            (target / filename).write_text(content, encoding="utf-8", newline="\n")
    except OSError as exc:
        raise HTTPException(status_code=500, detail=f"Falha ao gravar arquivos do site: {exc}") from exc
    return {
        "name": body.name,
        "slug": slug,
        "path": str(target),
        "preview_url": f"http://127.0.0.1:8766/{slug}/",
        "files": ", ".join(files.keys()),
        "note": "Arquivos estaticos gravados no workspace local; o preview nao executa em servidor nem acessa outros arquivos do projeto.",
    }


@app.put("/sites/{slug}/files/{filename}", tags=["Criação de sites"], description="Atualize um dos quatro arquivos permitidos de um site dentro de outputs/sites. Não aceita caminho arbitrário.")
def update_site_file(slug: str, filename: str, body: SiteFileUpdate) -> dict[str, str]:
    allowed = {"index.html", "styles.css", "script.js", "README.md"}
    if filename not in allowed:
        raise HTTPException(status_code=400, detail=f"Arquivo permitido: {', '.join(sorted(allowed))}.")
    target = _site_dir(slug)
    if not target.is_dir():
        raise HTTPException(status_code=404, detail="Projeto de site nao encontrado.")
    path = (target / filename).resolve()
    if target.resolve() not in path.parents:
        raise HTTPException(status_code=400, detail="Caminho de arquivo fora da pasta permitida.")
    content = body.content.encode("utf-8")
    if len(content) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="Arquivo acima do limite de 512 KB.")
    path.write_bytes(content)
    return {"slug": slug, "file": filename, "path": str(path), "preview_url": f"http://127.0.0.1:8766/{slug}/"}


@app.get("/sites", tags=["Criação de sites"], description="Liste os sites locais gerados e seus endereços de preview.")
def list_sites() -> dict[str, object]:
    if not SITES_ROOT.is_dir():
        return {"sites": []}
    sites = []
    for item in sorted(SITES_ROOT.iterdir(), key=lambda entry: entry.name.casefold()):
        if item.is_dir() and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item.name):
            sites.append({"slug": item.name, "preview_url": f"http://127.0.0.1:8766/{item.name}/"})
    return {"sites": sites[:100]}
