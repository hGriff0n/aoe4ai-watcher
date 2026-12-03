def test_a_presenter_is_shown_until_removed(ctx, lua) -> None:
    lua("""UI_AddChild("ScarDefault", "XamlPresenter", "Wait", {
        Xaml = "<Grid/>", DataContext = UI_CreateDataContext({continue = UI_CreateCommand("Go")}),
    })""")
    assert ctx.capture.ui == {"Wait": "<Grid/>"}
    lua('UI_Remove("Wait")')
    lua('UI_Remove("Wait")')
    assert ctx.capture.ui == {}
