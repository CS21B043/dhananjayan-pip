"""Plain-text rendering for the terminal. Mirrors packages/dhananjayan-js/src/card.js."""
from __future__ import annotations

import os
import sys
import textwrap
from typing import Any

WIDTH = 64


def _color() -> bool:
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def _paint(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _color() else text


def accent(text: str) -> str:
    return _paint("38;5;208", text)


def bold(text: str) -> str:
    return _paint("1", text)


def dim(text: str) -> str:
    return _paint("2", text)


def period(item: dict[str, Any]) -> str:
    start = item["start"][:4]
    end = "now" if item["end"] is None else item["end"][:4]
    return start if start == end else f"{start}–{end}"


def wrap(text: str, indent: str = "  ") -> str:
    return textwrap.fill(text, WIDTH, initial_indent=indent, subsequent_indent=indent)


def card(archive: dict[str, Any]) -> str:
    p, links = archive["profile"], archive["profile"]["links"]
    lines = ["", "  " + bold(p["name"]), "  " + accent(p["headline"]), wrap(p["summary"]), ""]
    for item in archive["experience"]:
        org, role = item["organization"].split(",")[0], item["role"].split(",")[0]
        lines.append(f"  {dim(period(item).ljust(9))} {org} {dim('·')} {role}")
    lines += [
        "",
        f"  {accent('web')}   {links['website'].removeprefix('https://')}",
        f"  {accent('mail')}  {links['email'].removeprefix('mailto:')}",
        f"  {accent('in')}    {links['linkedin'].removeprefix('https://www.')}",
        f"  {accent('gh')}    {links['githubPrimary'].removeprefix('https://')}",
        "",
        dim("  more: dhananjayan work · projects · writing · read <id>"),
        "",
    ]
    return "\n".join(lines)


def work(archive: dict[str, Any]) -> str:
    out = [""]
    for item in archive["experience"]:
        out.append(f"  {accent(period(item))}  {bold(item['organization'])}")
        out.append(f"    {item['role']} {dim('· ' + item['place'])}")
        out.append(wrap(item["summary"], "    "))
        for h in item["highlights"]:
            out.append(textwrap.fill("• " + h, WIDTH, initial_indent="    ", subsequent_indent="      "))
        out.append("")
    return "\n".join(out)


def projects(items: list[dict[str, Any]]) -> str:
    out = [""]
    for item in items:
        out.append(f"  {bold(item['name'])} {dim('· ' + item['context'])}")
        out.append(wrap(item["summary"], "    "))
        link = item["url"] or item["demo"]
        if link:
            out.append("    " + accent(link))
        out.append("")
    return "\n".join(out)


def writing(items: list[dict[str, Any]]) -> str:
    out = [""]
    for item in items:
        out.append(f"  {dim(item['date'])}  {bold(item['title'])}")
        out.append(f"              {dim('dhananjayan read ' + item['id'])}")
    out.append("")
    return "\n".join(out)


def read(item: dict[str, Any]) -> str:
    head = f"\n  {bold(item['title'])}\n  {dim(item['date'])}\n"
    if "body" in item:
        paragraphs = [wrap(par.strip()) for par in item["body"].split("\n\n") if par.strip()]
        return head + "\n" + "\n\n".join(paragraphs) + "\n"
    return head + "\n" + wrap(item["summary"]) + "\n\n  " + accent(item["url"]) + "\n"
