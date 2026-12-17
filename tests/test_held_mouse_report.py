"""A client reports a held mouse button as "mouse_left". Taken as a key, the
end-of-run release looked up its key code and the task failed with
KeyError: 'mouse_left' after a drawing stroke."""

from freefall.act.events import HeldState, release_all, seed_held


def test_a_reported_mouse_button_is_the_held_button_not_a_key():
    held = HeldState()
    seed_held(held, ["shift", "mouse_left"])
    assert held.keys == ["shift"] and held.button == "left"
    kinds = [ev.kind for ev in release_all(held)]  # no KeyError
    assert kinds == ["mouse_up", "key_up"]
    assert held.button is None and held.keys == []


def test_other_buttons_and_a_bare_mouse_name():
    held = HeldState()
    seed_held(held, ["mouse_right"])
    assert held.button == "right" and held.keys == []
    held = HeldState()
    seed_held(held, ["Mouse"])
    assert held.button == "left"


def test_an_unreported_button_stays_as_the_executor_knows_it():
    held = HeldState(button="left")
    seed_held(held, ["cmd"])
    assert held.button == "left" and held.keys == ["cmd"]


def test_reported_key_names_become_keys_the_executor_can_let_go_of():
    held = HeldState()
    seed_held(held, ["ctrl", "RightAlt", "mouse_left", "no-such-key", "shift", "shift"])
    assert held.keys == ["control", "rightoption", "shift"] and held.button == "left"
    assert [ev.kind for ev in release_all(held)] == ["mouse_up", "key_up", "key_up", "key_up"]
