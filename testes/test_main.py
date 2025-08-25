import builtins

from app.main import main


def test_main_prints_hello(monkeypatch):
    outputs = []

    def fake_print(*args, **kwargs):  # type: ignore[no-redef]
        outputs.append(" ".join(map(str, args)))

    monkeypatch.setattr(builtins, "print", fake_print)

    main()

    assert any("Hello from template-python!" in line for line in outputs)
