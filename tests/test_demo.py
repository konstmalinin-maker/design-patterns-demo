import subprocess
import sys
from pathlib import Path

import pytest

from demo import main


@pytest.mark.parametrize(("arguments", "output"), [
    (["notify", "email", "Анна", "Заказ принят"], "[EMAIL] Кому: Анна | Заказ принят"),
    (["shipping", "express", "2", "10"], "Доставка: 900.00 RUB"),
    (["checkout", "pickup", "2", "10", "0.29"], "Stripe: списано 29 RUB"),
    (["checkout", "standard", "2", "10", "500", "--payment", "cash"],
     "Наложенный платёж: 900.00 RUB при получении"),
])
def test_cli_executable(arguments, output):
    result = subprocess.run(
        [sys.executable, str(Path(__file__).parents[1] / "demo.py"), *arguments],
        encoding="utf-8", capture_output=True, check=True,
    )
    assert output in result.stdout
    assert not result.stderr


@pytest.mark.parametrize("arguments", [
    ["notify", "telegram", "user", "message"],
    ["shipping", "pickup", "-1", "10"],
    ["checkout", "pickup", "1", "10", "0"],
])
def test_cli_invalid_input(arguments, capsys):
    with pytest.raises(SystemExit) as caught:
        main(arguments)
    assert caught.value.code == 2
    assert "error:" in capsys.readouterr().err
