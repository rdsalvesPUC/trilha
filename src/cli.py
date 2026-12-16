"""The commands behind the skills: python cli.py <command> [text]."""

import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the plugin folder untouched (Codex)

COMMANDS = ["enable", "disable", "report", "search", "verify", "redact"]


def main():
    if sys.version_info < (3, 11):
        print(f"O trilha precisa do Python 3.11 ou mais novo; este é o "
              f"{sys.version_info.major}.{sys.version_info.minor}.")
        return 1
    from trilha import project

    parser = argparse.ArgumentParser(prog="trilha")
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("text", nargs="*", help="search words, or the excerpt to redact")
    parser.add_argument("--project", default=".", help="any folder inside the repository")
    parser.add_argument("--data-dir", help="plugin data folder, when the platform tells it")
    parser.add_argument("--author", help="whose logs (default: the gh login)")
    parser.add_argument("--quiet", action="store_true", help="print nothing")
    parser.add_argument("--no-open", action="store_true", help="do not open the browser")
    parser.add_argument("--limit", type=int, default=10, help="search results to show")
    parser.add_argument("--full", action="store_true", help="show whole prompts")
    args = parser.parse_args()

    if args.command == "enable":
        # A variable the platform did not replace is not a folder.
        data_dir = args.data_dir if args.data_dir and "$" not in args.data_dir else None
        ok, messages = project.enable(args.project, data_dir)
    elif args.command == "disable":
        ok, messages = project.disable(args.project)
    else:
        root = project.enabled_root(args.project)
        if root is None:
            ok, messages = False, ["O trilha não está ligado neste projeto."]
        else:
            ok, messages = {"report": report, "search": search,
                            "verify": check, "redact": redact}[args.command](root, args)
    if not args.quiet:
        print("\n".join(messages))
    return 0 if ok else 1


def _author(args):
    from trilha import project

    return args.author or project.github_login() or "unknown"


def report(root, args):
    """Opens a copy of the page with the logs inside, outside the project."""
    import json
    import tempfile

    from trilha import project
    from trilha.record import LOG_DIR

    project.install_page(root)
    folder = root / LOG_DIR
    files = {path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8", errors="replace")
             for path in sorted(folder.glob("*/*.jsonl"))}
    if (folder / project.MEMBERS).is_file():
        files[project.MEMBERS] = (folder / project.MEMBERS).read_text(encoding="utf-8",
                                                                      errors="replace")
    data = json.dumps(files, ensure_ascii=False).replace("</", "<\\/")
    copy = Path(tempfile.gettempdir()) / f"trilha-{root.name}.html"
    copy.write_text(project.PAGE.read_text(encoding="utf-8").replace("/*FILES*/null", data, 1),
                    encoding="utf-8")
    messages = [f"Relatório do projeto: {copy}",
                f"No repositório fica {(folder / project.PAGE.name).relative_to(root).as_posix()}: "
                "o professor abre com dois cliques e escolhe a pasta trilha."]
    when = project.last_prompt(root, _author(args))
    messages.append(f"Seu último prompt gravado: {when:%d/%m/%Y %H:%M}" if when
                    else "Nenhum prompt seu gravado neste projeto ainda.")
    if not args.no_open:
        import webbrowser

        if not webbrowser.open(copy.as_uri()):
            messages.append("Abra o arquivo acima com dois cliques.")
    return True, messages


def search(root, args):
    from trilha.report import search as find, snippet

    words = " ".join(args.text).split()
    if not words:
        return False, ["Diga o que procurar."]
    found = find(root, words)
    if not found:
        return True, ["Nada encontrado."]
    messages = []
    for p in found[:max(1, args.limit)]:
        text = p["text"] if args.full else snippet(p["text"], words)
        messages.append(f"{p['when']:%d/%m/%Y %H:%M} · {p['author']} · "
                        f"{p['branch'] or 'sem branch'} · sessão {p['session'][:8]}\n  {text}")
    if len(found) > len(messages):
        messages.append(f"(mais {len(found) - len(messages)} resultados mais antigos)")
    return True, messages


def check(root, args):
    from trilha.record import LOG_DIR
    from trilha.report import load

    files = list((root / LOG_DIR).glob("*/*.jsonl"))
    prompts, broken = load(root)
    if broken:
        messages = ["ALTERADO: o registro não confere nestes arquivos."]
        messages += [f"- {path.relative_to(root).as_posix()}: a partir da linha {line}"
                     for path, line in sorted(broken.items())]
    else:
        messages = [f"Íntegro: {len(prompts)} prompt(s) em {len(files)} sessão(ões) conferem."]
    manual = sorted(t for p in prompts for t in p["manual"])
    if manual:
        messages.append(f"Ocultações manuais registradas: {len(manual)} (em "
                        f"{', '.join(dict.fromkeys(f'{t:%d/%m/%Y %H:%M}' for t in manual))}).")
    messages.append("Linhas cortadas do fim de um arquivo não aparecem aqui; o histórico do "
                    "Git mostra.")
    return not broken, messages


def redact(root, args):
    from trilha.record import LOG_DIR, _file_name_part, redact_log

    text = " ".join(args.text).strip()
    if len(text) < 3 or "dado ocultado" in text:
        return False, ["Informe o trecho exato a ocultar (pelo menos 3 caracteres)."]
    author = _author(args)
    changed, broken = 0, []
    # "unknown": prompts recorded before the GitHub login was found.
    for folder in dict.fromkeys([_file_name_part(author), "unknown"]):
        for path in sorted((root / LOG_DIR / folder).glob("*.jsonl")):
            try:
                changed += redact_log(path, text)
            except ValueError:
                broken.append(path.relative_to(root).as_posix())
    messages = [f"Trecho ocultado em {changed} prompt(s)."
                if changed else "Trecho não encontrado nos seus registros desta pasta."]
    if broken:
        messages.append("Não mexi em arquivos com o registro já alterado (rode `verificar`): "
                        + ", ".join(broken))
    if changed:
        messages.append("Atenção: o que já foi commitado continua no histórico do Git. Se era "
                        "uma senha ou chave, troque-a. Registros que estão só em outra branch "
                        "não foram alterados.")
    return not broken, messages


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
