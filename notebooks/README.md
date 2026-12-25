# Практики по нейросетевым технологиям

Открывайте ноутбуки из каталога notebooks в Python 3.12. Установите зависимости командой `python -m pip install -r ../requirements.txt`. Для сегментации сначала выполните `python prepare_aero.py`. Для GPT-2 сохраните [корпус Достоевского](https://gitlab.com/z00logist/artificial-dostoevsky/-/raw/main/data/corpus.txt) в `data/corpus.txt`. Остальные данные и веса загружаются при запуске.

| Практика | Эксперимент |
|---|---|
| [PyTorch](pytorch_intro.ipynb) | Три функции потерь, два оптимизатора и MLP |
| [Свёртки](cnn_intro.ipynb) | Фильтры и проверка ручных реализаций |
| [CNN](simple_cnn_model.ipynb) | MaxPool и собственная сеть |
| [Перенос обучения](cnn_transfer-students.ipynb) | ResNet и MobileNet на Oxford Pets |
| [Сегментация](segmentation.ipynb) | U-Net, четыре функции потерь на 288 кадрах AeroScapes |
| [Энкодер](transformer_encoder.ipynb) | BPE, внимание и классификация RuReviews |
| [GPT-2](llm.ipynb) | Перенос весов и 60 шагов обучения с русским словарём |

Короткие запуски на подвыборках служат для проверки алгоритмов. Размеры выборок и настройки приведены в коде.
