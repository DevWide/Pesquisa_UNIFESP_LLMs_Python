import typer, json, os
from rich.console import Console
from rich.panel   import Panel
from rich.table   import Table
from datetime     import datetime
from modules.elicitacao    import ElicitacaoModule
from modules.validacao     import ValidacaoModule
from modules.especificacao import EspecificacaoModule
from config                import OUTPUT_DIR

app     = typer.Typer(help="RE-LLM Framework — Mestrado UNIFESP")
console = Console()

def _salvar(conteudo: str, prefixo: str, ext: str = "txt") -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    caminho = f"{OUTPUT_DIR}/{prefixo}_{ts}.{ext}"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    return caminho

@app.command()
def elicitar(
    dominio: str = typer.Argument(..., help="Descrição do domínio"),
    provider: str = typer.Option("gemini", help="gemini ou openai"),
):
    """Gera perguntas de elicitação para o domínio informado."""
    console.print(Panel(f"[bold]Elicitação[/bold] — {provider}", style="blue"))
    resultado = ElicitacaoModule(provider).gerar_perguntas(dominio)
    console.print(resultado)
    console.print(f"\n[green]✓ Salvo em:[/green] {_salvar(resultado, 'elicitacao')}")

@app.command()
def validar(
    arquivo: str = typer.Argument(..., help="Arquivo .txt com requisitos"),
    provider: str = typer.Option("gemini", help="gemini ou openai"),
):
    """Valida requisitos detectando ambiguidades e conflitos."""
    console.print(Panel(f"[bold]Validação[/bold] — {provider}", style="yellow"))
    resultado = ValidacaoModule(provider).validar_arquivo(arquivo)
    if "erro" in resultado:
        console.print(f"[red]Erro:[/red] {resultado['erro']}")
        return
    resumo = resultado.get("resumo", {})
    t = Table(title="Resumo da Validação")
    t.add_column("Métrica", style="cyan")
    t.add_column("Valor",   style="white")
    t.add_row("Modelo",           resultado.get("modelo_usado", "-"))
    t.add_row("Total analisados", str(resumo.get("total_analisados", "-")))
    t.add_row("Total problemas",  str(resumo.get("total_problemas", "-")))
    t.add_row("Ambiguidades",     str(resumo.get("ambiguidades", 0)))
    t.add_row("Conflitos",        str(resumo.get("conflitos", 0)))
    t.add_row("Incompletudes",    str(resumo.get("incompletudes", 0)))
    t.add_row("Inconsistências",  str(resumo.get("inconsistencias", 0)))
    console.print(t)
    for p in resultado.get("problemas", []):
        console.print(f"\n[bold red]{p['tipo']}[/bold red] — {p['id_requisito']}")
        console.print(f"  Problema: {p['descricao']}")
        console.print(f"  Sugestão: {p['sugestao']}")
    console.print(f"\n[green]✓ Salvo em:[/green] {_salvar(json.dumps(resultado, ensure_ascii=False, indent=2), 'validacao', 'json')}")

@app.command()
def especificar(
    arquivo: str  = typer.Argument(..., help="Arquivo .txt com requisitos"),
    formato: str  = typer.Option("srs", help="srs ou userstories"),
    provider: str = typer.Option("gemini", help="gemini ou openai"),
):
    """Gera SRS IEEE 830 ou User Stories."""
    console.print(Panel(f"[bold]Especificação[/bold] — {formato.upper()} — {provider}", style="green"))
    with open(arquivo, encoding="utf-8") as f:
        texto = f.read()
    m = EspecificacaoModule(provider)
    resultado = m.gerar_srs(texto) if formato == "srs" else m.gerar_user_stories(texto)
    console.print(resultado)
    console.print(f"\n[green]✓ Salvo em:[/green] {_salvar(resultado, f'especificacao_{formato}')}")

if __name__ == "__main__":
    app()
