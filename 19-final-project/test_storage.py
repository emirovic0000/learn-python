from pathlib import Path
from tempfile import TemporaryDirectory

from main import load, save

with TemporaryDirectory() as folder:
    path = Path(folder) / "demo.txt"
    assert load(path) == []
    save(path, [100, 250, 50])
    assert load(path) == [100, 250, 50]
    print(sum(load(path)))
