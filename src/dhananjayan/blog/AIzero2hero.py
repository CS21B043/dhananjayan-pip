"""Kept from dhananjayan 1.0: `from dhananjayan.blog import AIzero2hero; print(AIzero2hero.day1())`."""
from .._archive import load


def day1() -> str:
    """AI, zero to hero · Day 1: diffusion LLMs and 'almost surely' (July 2025)."""
    return next(item["body"] for item in load()["writing"] if item["id"] == "ai-zero-to-hero-day-1")
