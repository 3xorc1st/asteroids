import types

import main


def test_main_uses_screen_width_and_height(monkeypatch):
    initialized = False
    set_mode_calls = []

    class FakeClock:
        def tick(self, _fps):
            return 16.0

    class FakeDisplay:
        def __init__(self):
            self.screen = None

        def set_mode(self, size):
            set_mode_calls.append(size)
            self.screen = object()
            return self.screen

        def flip(self):
            return None

    class FakePygameModule(types.SimpleNamespace):
        version = types.SimpleNamespace(ver="test")

        def __init__(self):
            self.display = FakeDisplay()
            self.event = types.SimpleNamespace(get=lambda: [])
            self.QUIT = "QUIT"
            self.time = types.SimpleNamespace(Clock=FakeClock)

        def init(self):
            nonlocal initialized
            initialized = True

    fake_pygame = FakePygameModule()
    monkeypatch.setattr(main, "pygame", fake_pygame)
    monkeypatch.setattr(main, "log_state", lambda: None)

    main.main()

    assert initialized is True
    assert set_mode_calls == [(1280, 720)]
