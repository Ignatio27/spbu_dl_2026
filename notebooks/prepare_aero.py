"""Загрузка воспроизводимой подвыборки AeroScapes (индексные маски)."""
import json
import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
from time import sleep

repo = 'dronefreak/Aeroscapes'
revision = '33483ab256422639bb2ec4fb6d24d9eb10b44495'
root = Path('data/aeroscapes')


def fetch(name):
    path = root / name
    if path.exists():
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    for i in range(5):
        try:
            url = f'https://huggingface.co/datasets/{repo}/resolve/{revision}/data/{name}'
            with urlopen(url, timeout=30) as f:
                data = f.read()
            if not data.startswith((b'\xff\xd8', b'\x89PNG')):
                raise ValueError(name)
            path.write_bytes(data)
            return
        except OSError:
            if i == 4:
                raise
            sleep(2**i)


if __name__ == '__main__':
    with urlopen(f'https://huggingface.co/api/datasets/{repo}/revision/{revision}') as response:
        names = [e['rfilename'] for e in json.load(response)['siblings']]
    files = []
    rng = random.Random(42)
    for split, count in [('train', 240), ('val', 48)]:
        keys = sorted(Path(n).stem for n in names if n.startswith(f'data/images/{split}/'))
        for key in rng.sample(keys, count):
            files.extend([f'images/{split}/{key}.jpg', f'masks/{split}/{key}.png'])
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(fetch, files))
    print(len(files) // 2, 'пар')
