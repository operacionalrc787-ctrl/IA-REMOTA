"""
title: Agenda IA — catálogo e criação local
author: Projeto Agenda IA
version: 1.0.0
description: Busca as skills e referências do projeto sob demanda, pesquisa GitHub público e cria sites estáticos em outputs/sites.
"""
from __future__ import annotations

import json
import re
import time
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


_ROOT_HINT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
ROOT = next((path for path in (_ROOT_HINT, *_ROOT_HINT.parents) if (path / "github-skills").is_dir()), _ROOT_HINT)
SKILLS_ROOT = ROOT / "github-skills"
REPOS_CATALOG = ROOT / "REPOS-GITHUB-GRATUITOS.md"
SITES_ROOT = ROOT / "outputs" / "sites"
MAX_BYTES = 512_000
CACHE: dict[str, tuple[float, dict]] = {}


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
        raise ValueError("Use um nome que gere um slug ASCII de até 48 caracteres.")
    return slug


def _site_dir(slug: str) -> Path:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Slug inválido.")
    base = SITES_ROOT.resolve()
    target = (SITES_ROOT / slug).resolve()
    if base not in target.parents:
        raise ValueError("Caminho fora de outputs/sites.")
    return target


def _github_get(url: str) -> dict:
    now = time.monotonic()
    cached = CACHE.get(url)
    if cached and now - cached[0] < 900:
        return cached[1]
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AgendaIA-OpenWebUI-Research",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    try:
        request = Request(url, headers=headers, method="GET")
        with urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise RuntimeError(f"GitHub REST retornou HTTP {exc.code}.") from exc
    except (URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Falha ao consultar a API pública do GitHub: {exc}") from exc
    CACHE[url] = (now, payload)
    return payload


class Tools:
    """Ferramentas locais limitadas aos catálogos e à pasta outputs/sites."""

    def search_project_catalog(self, query: str, limit: int = 8) -> str:
        """Pesquise sob demanda todas as skills locais e referências do catálogo de repositórios. Use isto antes de dizer que falta skill ou capacidade no projeto."""
        limit = max(1, min(int(limit), 15))
        terms = _terms(query)
        skills = []
        if SKILLS_ROOT.is_dir():
            for folder in SKILLS_ROOT.iterdir():
                path = folder / "SKILL.md"
                if not folder.is_dir() or not path.is_file():
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")[:8_000]
                name = re.search(r"(?m)^name:\s*(.+?)\s*$", text)
                description = re.search(r"(?m)^description:\s*(.+?)\s*$", text)
                record = {
                    "name": name.group(1).strip(" '\"") if name else folder.name,
                    "description": description.group(1).strip(" '\"") if description else "",
                    "path": f"github-skills/{folder.name}/SKILL.md",
                    "score": _score(folder.name + " " + text, terms),
                }
                if record["score"]:
                    skills.append(record)
        skills.sort(key=lambda item: (-item["score"], item["name"].casefold()))
        repos = []
        for line in _catalog_lines():
            if line.startswith("|") and "github.com/" in line:
                score = _score(line, terms)
                if score:
                    repos.append({"entry": line.strip(), "score": score})
        repos.sort(key=lambda item: -item["score"])
        return json.dumps({
            "query": query,
            "skills_total": sum(1 for folder in SKILLS_ROOT.iterdir() if (folder / "SKILL.md").is_file()) if SKILLS_ROOT.is_dir() else 0,
            "skills": skills[:limit],
            "repository_matches": repos[:limit],
            "catalog": "REPOS-GITHUB-GRATUITOS.md (531 referências; não clonadas/executadas)",
        }, ensure_ascii=False)

    def read_project_skill(self, name: str) -> str:
        """Leia o conteúdo de uma skill pelo nome exato, por exemplo landing-page-creation."""
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}", name):
            return "Nome de skill inválido."
        path = (SKILLS_ROOT / name / "SKILL.md").resolve()
        if SKILLS_ROOT.resolve() not in path.parents or not path.is_file():
            return "Skill não encontrada. Primeiro pesquise com search_project_catalog."
        return path.read_text(encoding="utf-8", errors="replace")[:60_000]

    def read_repository_catalog(self, query: str, limit: int = 10) -> str:
        """Pesquise entradas no catálogo local de 531 repositórios."""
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

    def search_github_repositories(self, query: str, limit: int = 10, sort: str = "stars") -> str:
        """Pesquise repositórios públicos pela GitHub REST API. Compara estrelas, forks, licença e atualização. Não clona nem executa código. Consulta uma issue mais comentada para os três primeiros como sinal separado."""
        limit = max(1, min(int(limit), 20))
        if sort not in {"stars", "updated", "forks"}:
            sort = "stars"
        url = "https://api.github.com/search/repositories?" + urlencode({"q": query, "sort": sort, "order": "desc", "per_page": limit})
        data = _github_get(url)
        repos = []
        for item in data.get("items", []):
            lic = item.get("license") or {}
            repo = {
                "name": item.get("full_name"), "url": item.get("html_url"),
                "description": item.get("description"), "stars": item.get("stargazers_count", 0),
                "forks": item.get("forks_count", 0), "license_spdx": lic.get("spdx_id") or "NOASSERTION",
                "pushed_at": item.get("pushed_at"), "archived": item.get("archived", False),
            }
            repos.append(repo)
        for repo in repos[:3]:
            issue_url = "https://api.github.com/search/issues?" + urlencode({
                "q": f"repo:{repo['name']} is:issue", "sort": "comments", "order": "desc", "per_page": 1,
            })
            try:
                issue = (_github_get(issue_url).get("items") or [None])[0]
                repo["most_commented_issue"] = ({"title": issue.get("title"), "comments": issue.get("comments", 0), "url": issue.get("html_url")} if issue else None)
            except RuntimeError as exc:
                repo["issue_lookup_error"] = str(exc)
        return json.dumps({
            "query": query, "total_count": data.get("total_count", 0), "repositories": repos,
            "note": "A issue mais comentada é uma amostra; não representa o total de comentários do repositório.",
            "license_note": "Confira a licença antes de reutilizar código; NOASSERTION não concede permissão.",
        }, ensure_ascii=False)

    def create_static_site(self, name: str, html: str, description: str = "", css: str = "", javascript: str = "", readme: str = "") -> str:
        """Crie HTML/CSS/JavaScript estáticos somente em outputs/sites/<slug>. Não executa servidor nem acessa outras pastas."""
        if not html or len(html.encode("utf-8")) > MAX_BYTES or len(css.encode("utf-8")) > MAX_BYTES or len(javascript.encode("utf-8")) > MAX_BYTES:
            return "HTML obrigatório; cada arquivo deve ter no máximo 512 KB."
        slug = _slug(name)
        target = _site_dir(slug)
        if target.exists():
            return f"O site {slug} já existe; escolha outro nome para preservar os arquivos."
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

    def update_static_site_file(self, slug: str, filename: str, content: str) -> str:
        """Atualize apenas index.html, styles.css, script.js ou README.md de um site já existente em outputs/sites."""
        if filename not in {"index.html", "styles.css", "script.js", "README.md"}:
            return "Arquivo permitido: index.html, styles.css, script.js, README.md."
        if len(content.encode("utf-8")) > MAX_BYTES:
            return "Arquivo acima do limite de 512 KB."
        target = _site_dir(slug)
        if not target.is_dir():
            return "Site não encontrado em outputs/sites."
        path = (target / filename).resolve()
        if target.resolve() not in path.parents:
            return "Caminho de arquivo fora da pasta permitida."
        path.write_text(content, encoding="utf-8", newline="\n")
        return json.dumps({"slug": slug, "file": filename, "preview_url": f"http://127.0.0.1:8766/{slug}/"}, ensure_ascii=False)

    def list_static_sites(self) -> str:
        """Liste os sites existentes em outputs/sites e seus previews."""
        if not SITES_ROOT.is_dir():
            return json.dumps({"sites": []})
        return json.dumps({"sites": [
            {"slug": path.name, "preview_url": f"http://127.0.0.1:8766/{path.name}/"}
            for path in sorted(SITES_ROOT.iterdir())
            if path.is_dir() and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.name)
        ][:100]}, ensure_ascii=False)
