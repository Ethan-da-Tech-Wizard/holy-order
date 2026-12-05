<!-- ==============================================================================
# Program: README.md
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 18, 2026
# Purpose: Root entry point and architectural guide for Holy Order, a historical 3D tactical simulation game built in Godot.
============================================================================== -->

# Holy Order

[![CI](https://github.com/Ethan-da-Tech-Wizard/holy-order/actions/workflows/ci.yml/badge.svg)](https://github.com/Ethan-da-Tech-Wizard/holy-order/actions/workflows/ci.yml)

A Godot game prototype following a displaced knight through desert, winter-convoy, and Omaha-inspired combat scenarios.

**Status:** Playable game prototype  
**Built with:** Godot 4, GDScript, procedural assets

[Project guide](docs/PROJECT_GUIDE.md) · [Every file explained](docs/FILE_GUIDE.md) · [Licenses and dependencies](docs/LICENSE_REVIEW.md)

## Start here

- [project.godot](project.godot) — Godot project settings: main scene, engine feature level, window size, rendering, audio, and physics configuration.
- [START-HERE.txt](START-HERE.txt) — Reference notes for START HERE: HOLY ORDER — THE FIRST DISPLACEMENT Original desert mission / The village update.
- [scenes/menu.tscn](scenes/menu.tscn) — Godot scene for menu; declares nodes, scripts, and resource references.
- [scripts/menu.gd](scripts/menu.gd) — Source module for menu; defines `_ready`, `add_text`, `launch`.

The following commands are taken from this project’s source/configuration. Install its prerequisites first.

```sh
godot --path . --editor
```

[Detailed setup, usage, and development notes](PROJECT_NOTES.md) preserve the previous project documentation.

## Repository layout

| Path | Role |
| --- | --- |
| [assets/](assets/) | Media and visual resources used by the project (66 tracked entries). |
| [docs/](docs/) | Project documentation, decisions, and reference material (10 tracked entries). |
| [reviews/](reviews/) | Historical reviews and development snapshots (685 tracked entries). |
| [scenes/](scenes/) | Godot scene definitions and resource references (4 tracked entries). |
| [scripts/](scripts/) | Game logic, actors, interactions, UI, and world behavior (103 tracked entries). |
| [tests/](tests/) | Automated checks and test fixtures (45 tracked entries). |
| [tools/](tools/) | Developer utilities and supporting automation (1 tracked entries). |

## Verification

Run the launcher unit tests and syntax checks locally (Python 3.9+, standard library only):

```sh
python3 -B -m py_compile launch-holy-order.py assets/make_audio.py tests/launcher_test.py
python3 -B -m unittest discover -s tests -p "*_test.py" -v
```

![Launcher verification and test suite output](assets/real-cli-proof.png)

## Scope and current limits

Use the Godot version declared in project.godot. Audio has a local generator, Poly Haven texture credits are recorded, and DejaVu font notices are included. Scenario scale and performance figures in historical reviews are not a new benchmark.

## Security & License

See [SECURITY.md](SECURITY.md) for vulnerability reporting and security scope. Original project code retains **MIT** terms in [LICENSE](LICENSE). Third-party libraries, media, data, models, and tools retain their own terms. See the [license review](docs/LICENSE_REVIEW.md) and [dependency inventory](docs/DEPENDENCIES.csv).
