# `UI_*`

`fakes/ui.py`: the calls that show a XAML presenter and wire its buttons. Types are in [readme.md](readme.md#argument-types); `Capture.ui` is in [driver.md](../driver.md#capture).

| Function | Returns | Behavior |
|---|---|---|
| `UI_AddChild(parent: any, kind: any, name: string, props: any)` | nil | Sets `Capture.ui[name]` to `props.Xaml` (nil when `props` is nil), replacing an earlier child of that name. Nothing is rendered or parsed |
| `UI_Remove(name: string)` | nil | Drops `Capture.ui[name]`; a name not shown is a no-op |
| `UI_CreateCommand(function_name: string)` | string | `function_name` itself. A button is never pressed by the runner: a test presses it by calling that global (`runner.env.globals.AoE4AIWait_Continue()`) |
| `UI_CreateDataContext(table: any)` | table | `table`, unchanged |
