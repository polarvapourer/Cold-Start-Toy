# Cold-start toy

A one-number simulation of the cold-start problem described in Google Research's
"Commitment tuning" blog post (December 2026) and arXiv paper 2604.25907.

The "model" is a single number. Training nudges it by p^(1-q) * (1-p), where p is
the chance of a correct answer and q is the commitment dial. The program counts the
steps needed to go from a one-in-a-million success chance to 50%.

This is a teaching toy, not a reproduction of the paper's experiments.

## Requirements

Python 3.10 or newer. No other packages.

## Run

    python cold_start.py
    python cold_start.py --start 0.001 --q 0 0.5 1
    python cold_start.py --help

## Download

- [Download cold-start-toy.exe](https://github.com/polarvapourer/Cold-Start-Toy/releases/download/v1.0.0/cold-start-toy.exe)
- [Latest release](https://github.com/polarvapourer/Cold-Start-Toy/releases/latest)

## Test

    python -m unittest -v

## Refrences
Lin, C.-C. and Ie, E. (2026). How fast should a model commit to supervision? Training reasoning models on the tsallis loss continuum. arXiv. Available at: [How fast should a model commit to supervision? Training reasoning models on the tsallis loss continuum Paper](https://arxiv.org/abs/2604.25907v3) .

## License

[MIT License](https://github.com/polarvapourer/Cold-Start-Toy?tab=MIT-1-ov-file#)