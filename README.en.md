# Miopia — A última luz da mata

[Português](README.md) · [Download source ZIP](https://github.com/miopia-game/miopia/archive/refs/heads/main.zip) · [Gameplay](docs/midia/gameplay-coruja.gif)

Lume is a nearsighted firefly exploring a forest in a drought. Throw a spark to reveal the next landing spot. The same light may draw a predator closer. Explore four biomes, collect dew and restore the roots of the forest.

![Lume lights a branch before jumping](docs/midia/gameplay-bosque.gif)

## Play

Extract the entire ZIP into a writable folder. The first launch may need internet access to prepare the Python environment and Pygame CE 2.5.8.

| Platform | Start |
|---|---|
| Windows | Open `rodar.bat` |
| macOS | Open `Jogar Miopia.command` or run `./rodar.sh` |
| Linux | Run `./rodar.sh` |

The game menus are in Portuguese. Select **Jogar história** to start the story, **Como jogar** for controls or **Campo de testes** to practise without changing story progress.

## Controls

Walk with A/D or the arrow keys. Press Space to jump, release and press again to flap, or hold while falling to glide. Press K to light the surroundings, G to throw a spark when available and E to interact. Open the map with M or Tab, pause with Esc, toggle sound with F10 and switch fullscreen with F11.

Use **Salvar e voltar ao menu** from the pause menu to save and return. [Detailed controls and save locations in Portuguese](GUIA.md).

## Development

From the repository root, use a compatible Python in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m src.main --smoke
python -m src.main
```

Six software engineering students at Universidade São Judas Tadeu built this game together. The team used generative AI for aspects of planning, code, art and documentation, then tested and integrated the work. [Team and individual contributions](docs/AUTORIA.md) · [Academic project and AI disclosure](PROJETO.md) · [Asset credits](docs/CREDITOS_RECURSOS.md) · [Runtime licenses](docs/licencas-runtime/FONTES.md).
