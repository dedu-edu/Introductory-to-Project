"""Агуулгын өгөгдлийн загвар (бүрдэл №5): SECTION → PAGE → ENTRY → EXAMPLE."""

from .entry import Entry
from .example import Example
from .page import Page
from .section import Section

__all__ = ["Section", "Page", "Entry", "Example"]
