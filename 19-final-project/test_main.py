from pathlib import Path
from tempfile import TemporaryDirectory

from main import amount, load, save, total


for invalid in ["abc", "", "0", "-5", "1.5"]:
    assert amount(invalid) is None
assert amount("250") == 250
assert total([]) == 0
assert total([100, 250]) == 350

with TemporaryDirectory() as folder:
    path = Path(folder) / "test_expenses.txt"
    assert load(path) == []
    save(path, [100, 250])
    assert load(path) == [100, 250]
    save(path, [50])
    assert load(path) == [50]

print("OK")
