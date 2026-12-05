"""UI_* fakes: a XAML presenter is recorded by name, with its Xaml, until it is removed."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context


def fakes(ctx: Context) -> Dict[str, Callable]:
    capture = ctx.capture

    def UI_AddChild(parent: Any, kind: Any, name: Any, props: Any) -> None:
        name = ctx.string("UI_AddChild", name, 3)
        capture.ui[name] = props["Xaml"] if props is not None else None

    def UI_Remove(name: Any) -> None:
        capture.ui.pop(ctx.string("UI_Remove", name), None)

    def UI_CreateCommand(function_name: Any) -> str:
        # The game's command object is opaque; a test runs the named global to press it
        return ctx.string("UI_CreateCommand", function_name)

    def UI_CreateDataContext(table: Any) -> Any:
        return table

    return {'UI_AddChild': UI_AddChild, 'UI_Remove': UI_Remove, 'UI_CreateCommand': UI_CreateCommand,
            'UI_CreateDataContext': UI_CreateDataContext}
