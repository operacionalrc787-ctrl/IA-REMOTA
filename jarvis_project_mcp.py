"""Bounded stdio MCP server that connects Jarvis to this Agenda IA project."""
from __future__ import annotations

import json
import os
import re
import time
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parent
SKILLS_ROOT = ROOT / "github-skills"
REPOS_CATALOG = ROOT / "REPOS-GITHUB-GRATUITOS.md"
SITES_ROOT = ROOT / "outputs" / "sites"
MAX_BYTES = 512_000
_CACHE: dict[str, tuple[float, dict]] = {}
server = FastMCP("Agenda IA project tools")


def _terms(query: str) -> list[str]:
    return [term.casefold() for term in re.findall(r"[\w-]+", query) if len(term) > 1]


def _score(text: str, terms: list[str]) -> int:
    folded = text.casefold()
    return sum(folded.count(term) for term in terms)


def _catalog_lines() -> list[str]:
    if not REPOS_CATALOG.is_file():
        return []
    return REPOS_CATALOG.read_text(encoding="utf-8", errors="replace")[:1_500_000].splitlines()


def _slug(name: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    if not slug or len(slug) > 48:
        raise ValueError("Use um nome que gere slug ASCII de até 48 caracteres.")
    return slug


def _site_dir(slug: str) -> Path:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Slug inválido.")
    base = SITES_ROOT.resolve()
    target = (SITES_ROOT / slug).resolve()
    if base not in target.parents:
        raise ValueError("O caminho deve permanecer em outputs/sites.")
    return target


def _github_get(url: str) -> dict:
    now = time.monotonic()
    cached = _CACHE.get(url)
    if cached and now - cached[0] < 900:
        return cached[1]
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AgendaIA-Jarvis-Local-Research",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        request = Request(url, headers=headers, method="GET")
        with urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise RuntimeError(f"GitHub REST retornou HTTP {exc.code}.") from exc
    except (URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Falha na consulta pública ao GitHub: {exc}") from exc
    _CACHE[url] = (now, payload)
    return payload


@server.tool()
def search_project_catalog(query: str, limit: int = 8) -> str:
    """Pesquise sob demanda todas as skills locais e o catálogo do projeto. Chame antes de concluir que falta uma skill ou capacidade."""
    limit = max(1, min(int(limit), 15))
    terms = _terms(query)
    skills: list[dict[str, object]] = []
    if SKILLS_ROOT.is_dir():
        for folder in SKILLS_ROOT.iterdir():
            path = folder / "SKILL.md"
            if not folder.is_dir() or not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="replace")[:8_000]
            name = re.search(r"(?m)^name:\s*(.+?)\s*$", text)
            description = re.search(r"(?m)^description:\s*(.+?)\s*$", text)
            score = _score(folder.name + " " + text, terms)
            if score:
                skills.append({
                    "name": name.group(1).strip(" '\"") if name else folder.name,
                    "description": description.group(1).strip(" '\"") if description else "",
                    "path": f"github-skills/{folder.name}/SKILL.md",
                    "score": score,
                })
    skills.sort(key=lambda row: (-int(row["score"]), str(row["name"]).casefold()))
    repos = []
    for line in _catalog_lines():
        if line.startswith("|") and "github.com/" in line:
            score = _score(line, terms)
            if score:
                repos.append({"entry": line.strip(), "score": score})
    repos.sort(key=lambda row: -int(row["score"]))
    total = sum(1 for folder in SKILLS_ROOT.iterdir() if (folder / "SKILL.md").is_file()) if SKILLS_ROOT.is_dir() else 0
    return json.dumps({"query": query, "skills_total": total, "skills": skills[:limit], "repositories": repos[:limit]}, ensure_ascii=False)


@server.tool()
def read_project_skill(name: str) -> str:
    """Leia uma skill pelo nome exato retornado por search_project_catalog."""
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}", name):
        return "Nome de skill inválido."
    path = (SKILLS_ROOT / name / "SKILL.md").resolve()
    if SKILLS_ROOT.resolve() not in path.parents or not path.is_file():
        return "Skill não encontrada. Pesquise primeiro com search_project_catalog."
    return path.read_text(encoding="utf-8", errors="replace")[:60_000]


@server.tool()
def read_repository_catalog(query: str, limit: int = 10) -> str:
    """Pesquise entradas do catálogo local de 531 referências GitHub."""
    limit = max(1, min(int(limit), 25))
    terms = _terms(query)
    matches = []
    for line in _catalog_lines():
        if line.startswith("|") and "github.com/" in line:
            score = _score(line, terms)
            if score:
                matches.append((score, line.strip()))
    matches.sort(key=lambda item: -item[0])
    return json.dumps({"query": query, "matches": [line for _, line in matches[:limit]]}, ensure_ascii=False)


@server.tool()
def search_github_repositories(query: str, limit: int = 10, sort: str = "stars") -> str:
    """Pesquise repositórios públicos pela API REST do GitHub. Retorna estrelas, forks, licença e atualização; consulta a issue mais comentada dos três primeiros como amostra. Não clona nem executa código."""
    limit = max(1, min(int(limit), 20))
    if sort not in {"stars", "updated", "forks"}:
        sort = "stars"
    url = "https://api.github.com/search/repositories?" + urlencode({"q": query, "sort": sort, "order": "desc", "per_page": limit})
    data = _github_get(url)
    repos = []
    for item in data.get("items", []):
        license_data = item.get("license") or {}
        repo = {
            "name": item.get("full_name"), "url": item.get("html_url"), "description": item.get("description"),
            "stars": item.get("stargazers_count", 0), "forks": item.get("forks_count", 0),
            "license_spdx": license_data.get("spdx_id") or "NOASSERTION", "pushed_at": item.get("pushed_at"),
            "archived": item.get("archived", False),
        }
        repos.append(repo)
    for repo in repos[:3]:
        issue_url = "https://api.github.com/search/issues?" + urlencode({
            "q": f"repo:{repo['name']} is:issue", "sort": "comments", "order": "desc", "per_page": 1,
        })
        try:
            issue = (_github_get(issue_url).get("items") or [None])[0]
            repo["most_commented_issue"] = ({
                "title": issue.get("title"), "comments": issue.get("comments", 0), "url": issue.get("html_url"),
            } if issue else None)
        except RuntimeError as exc:
            repo["issue_lookup_error"] = str(exc)
    return json.dumps({
        "query": query, "total_count": data.get("total_count", 0), "repositories": repos,
        "metric_note": "A issue mais comentada é uma amostra e não o total de comentários do projeto.",
        "license_note": "Confira a licença antes de reutilizar código; NOASSERTION não concede permissão.",
    }, ensure_ascii=False)


@server.tool()
def create_static_site(name: str, html: str, description: str = "", css: str = "", javascript: str = "", readme: str = "") -> str:
    """Crie um site estático em outputs/sites/<slug>; não tem acesso geral ao disco nem executa código no servidor."""
    if not html or any(len(text.encode("utf-8")) > MAX_BYTES for text in (html, css, javascript)):
        return "HTML obrigatório e limite de 512 KB por arquivo."
    slug = _slug(name)
    target = _site_dir(slug)
    if target.exists():
        return f"O site {slug} já existe; use outro nome para preservar os arquivos."
    files = {
        "index.html": html, "styles.css": css, "script.js": javascript,
        "README.md": readme or f"# {name}\n\n{description}\n",
    }
    if sum(len(value.encode("utf-8")) for value in files.values()) > 1_000_000:
        return "Projeto acima do limite de 1 MB."
    target.mkdir(parents=True, exist_ok=False)
    for filename, content in files.items():
        (target / filename).write_text(content, encoding="utf-8", newline="\n")
    return json.dumps({"slug": slug, "path": str(target), "preview_url": f"http://127.0.0.1:8766/{slug}/", "files": list(files)}, ensure_ascii=False)


@server.tool()
def update_static_site_file(slug: str, filename: str, content: str) -> str:
    """Atualize somente index.html, styles.css, script.js ou README.md de um site em outputs/sites."""
    if filename not in {"index.html", "styles.css", "script.js", "README.md"}:
        return "Arquivo permitido: index.html, styles.css, script.js ou README.md."
    if len(content.encode("utf-8")) > MAX_BYTES:
        return "Arquivo acima de 512 KB."
    target = _site_dir(slug)
    if not target.is_dir():
        return "Site não encontrado em outputs/sites."
    path = (target / filename).resolve()
    if target.resolve() not in path.parents:
        return "Caminho de arquivo fora da pasta permitida."
    path.write_text(content, encoding="utf-8", newline="\n")
    return json.dumps({"slug": slug, "file": filename, "preview_url": f"http://127.0.0.1:8766/{slug}/"}, ensure_ascii=False)


@server.tool()
def list_static_sites() -> str:
    """Liste sites estáticos do projeto e seus endereços de preview local."""
    if not SITES_ROOT.is_dir():
        return json.dumps({"sites": []})
    sites = [
        {"slug": folder.name, "preview_url": f"http://127.0.0.1:8766/{folder.name}/"}
        for folder in sorted(SITES_ROOT.iterdir(), key=lambda path: path.name.casefold())
        if folder.is_dir() and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name)
    ]
    return json.dumps({"sites": sites[:100]}, ensure_ascii=False)


if __name__ == "__main__":
    server.run(transport="stdio")
