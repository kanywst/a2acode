"""The quickstart page only shows commands the CLI accepts."""

from __future__ import annotations

import re
import shlex
from html import unescape
from pathlib import Path

import pytest
import typer

from a2acode.cli import app

PAGE = Path(__file__).parent.parent / "site" / "index.html"


def _commands() -> list[str]:
    html = PAGE.read_text(encoding="utf-8")
    blocks = re.findall(r'<code class="cmd">(.*?)</code>', html, re.DOTALL)
    lines = "\n".join(unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks).splitlines()
    return [line for line in lines if line.startswith("a2acode ")]


def test_page_shows_the_commands_a_first_run_needs():
    shown = _commands()
    assert any(c.startswith("a2acode serve") for c in shown)
    assert any(c.startswith("a2acode call") for c in shown)


@pytest.mark.parametrize("command", _commands())
def test_cli_accepts_the_command(command: str):
    _, name, *args = shlex.split(command)
    group = typer.main.get_command(app)
    # Parses without running, so an unknown flag or missing argument raises.
    group.commands[name].make_context(name, args)
