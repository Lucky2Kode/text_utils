import os
import re
from collections import defaultdict

CATEGORIES = {
    "Git": [
        "git", "github", "gitlab", "branching", "commit", "merge", "rebase",
        "pull request", "version control",
    ],
    "Browser": [
        "browser", "chrome", "firefox", "safari", "extension", "web browser",
        "chromium", "devtools",
    ],
    "AI": [
        "artificial intelligence", "machine learning", "deep learning",
        "neural network", "natural language processing", "nlp", "generative ai",
        "large language model", "diffusion model", "ai model", "ai research",
    ],
    "AI Tools": [
        "ai tool", "ai tools", "openai", "gpt", "chatgpt", "llm", "copilot",
        "gemini", "productivity ai", "10 ai", "ai for", "using ai",
    ],
    "Claude": [
        "claude", "anthropic",
    ],
    "Linux": [
        "linux", "ubuntu", "debian", "fedora", "bash", "terminal", "shell",
        "unix", "command line", "zsh", "oh my zsh",
    ],
    "macOS": [
        "macos", "mac ", "osx", "homebrew", "iterm", "spotlight",
    ],
    "Docker": [
        "docker", "dockerfile", "container", "containerize", "docker compose",
        "docker swarm", "podman",
    ],
    "Kubernetes": [
        "kubernetes", "k8s", "kubectl", "helm", "pod ", "cluster",
        "deployment yaml", "ingress", "minikube",
    ],
    "WebSites": [
        "website", "web site", "landing page", "portfolio site", "static site",
        "web design", "html", "css", "frontend", "responsive design",
        "web development", "webpage",
    ],
}

CATEGORY_ORDER = [
    "Git", "Browser", "AI", "AI Tools", "Claude",
    "Linux", "macOS", "Docker", "Kubernetes", "WebSites", "Uncategorized",
]


def classify(title: str) -> str:
    lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for kw in keywords:
            if kw in lower:
                return category
    return "Uncategorized"


def parse_entries(path: str) -> list[tuple[str, str]]:
    entries = []
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]

    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue

        title = lines[i].strip()
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1

        if j < len(lines) and re.match(r"https?://", lines[j].strip()):
            url = lines[j].strip()
            entries.append((title, url))
            i = j + 1
        else:
            i += 1

    return entries


def group_entries(entries: list[tuple[str, str]]) -> dict[str, list[tuple[str, str]]]:
    groups: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for title, url in entries:
        groups[classify(title)].append((title, url))
    return groups


def _clear(path: str) -> None:
    if os.path.exists(path):
        open(path, "w").close()
        print(f"Cleared {path}")


def write_output(groups: dict[str, list[tuple[str, str]]], path: str) -> None:
    _clear(path)
    ordered = [c for c in CATEGORY_ORDER if c in groups]
    for cat in groups:
        if cat not in ordered:
            ordered.append(cat)

    with open(path, "w", encoding="utf-8") as f:
        for idx, category in enumerate(ordered):
            f.write(f"[{category}]\n")
            for title, url in groups[category]:
                f.write(f"{title}\n{url}\n")
            if idx < len(ordered) - 1:
                f.write("\n====\n\n")

    print(f"Output written to: {path}")
    for cat in ordered:
        print(f"  {cat}: {len(groups[cat])} item(s)")


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(__file__))
    entries = parse_entries(os.path.join(root, "input", "parser-input.txt"))
    print(f"Parsed {len(entries)} entries")
    groups = group_entries(entries)
    write_output(groups, os.path.join(root, "output", "parser-output.txt"))
