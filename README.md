# SuperFlex paper presentation

Juan Carlos Prieto and Juan Pedro Maestrone

A presentation for the MVA Geometry Processing and Geometric Deep Learning course.

- **Current presentation (v2)** · [PDF](SuperFlex_talk.pdf) · [Beamer source](SuperFlex_talk.tex)
- **V1** at commit `0a7cdba` · [Beamer source](https://github.com/JuanCarlosPrieto/SuperFlex_Presentation/blob/0a7cdba916bf71ac22ea038da823003d9fea6c20/SuperFlex_talk.tex) · [PDF](https://github.com/JuanCarlosPrieto/SuperFlex_Presentation/blob/0a7cdba916bf71ac22ea038da823003d9fea6c20/SuperFlex_talk.pdf)

The talk has 16 content slides, a closing slide, and an appendix for Q&A. Footer links connect main slides to related appendix slides and back.

## Build with Tectonic

From this directory:

```sh
tectonic SuperFlex_talk.tex
```

Speaker notes are in the Beamer source. To build them as a separate PDF at `build/notes/texput.pdf`:

```sh
mkdir -p build/notes
printf '%s\n' '\def\SuperFlexNotes{}\input{SuperFlex_talk.tex}' | tectonic --outdir build/notes -
```

## Present with Pympress

Edit each slide’s speaking cues and Q&A in its `\note{...}` in the Beamer source. Install [Pympress](https://pympress.github.io/README.html) and set up `pypdf` once:

```sh
brew install pympress
mkdir -p build/presenter
python3 -m venv build/presenter/venv
build/presenter/venv/bin/pip install pypdf
```

From this directory, rebuild the presenter PDF after editing the slides or notes:

```sh
mkdir -p build/presenter/notes
tectonic --outdir build/presenter SuperFlex_talk.tex
printf '%s\n' '\def\SuperFlexNotes{}\input{SuperFlex_talk.tex}' | tectonic --outdir build/presenter/notes -
build/presenter/venv/bin/python build_presenter.py
```

Open the presenter view:

```sh
"$(brew --prefix pympress)/libexec/bin/python" present.py --notes=after -t 20 build/presenter/SuperFlex_presenter.pdf
```

Extend your desktop to a second display. Use the arrow keys to advance and press `S` to swap screens. The presenter view shows your notes, current and next slides, and timer. Rebuild the presenter PDF after changing the slides or notes. The launcher keeps this layout separate from your usual Pympress layout.

## Experiment provenance

The figures in [assets/experiments](assets/experiments) come from experiment commit `67672ad95fcb362f7432c775ffe0748a605a42d0`. Our SSP runs used released checkpoints for inference. [Published figures][figures] · [Reviewer guide][review] · [Experiment report][report] · [Replay commands][replay]

| Slides | Figure files | Supporting source |
| --- | --- | --- |
| 11 | `lamp-baseline.png` | [Lamp run and upstream input][lamp] |
| 13 | `chair-mesh-two-views.png` | [Reference-chair distances][chair] |
| 14 | `img12-scene.png` | [RGB fits][rgb] |
| 15 | `img12-chair-checkpoints.png` | [Paired photo-chair measurements][checkpoints] |
| Q&A, lamp filtering | `img09-lamp-filter.png` | [Sampling and filtering controls][controls] |
| Q&A, kettle views | `kettle-two-views.png` | [RGB fits][rgb] |

## Geometry demonstrations and paper credits

Open [SuperFlex_geometry_notebook.ipynb](SuperFlex_geometry_notebook.ipynb) in Jupyter and run all cells from this folder to recreate `assets/demo_*.png`. The notebook uses NumPy, SciPy, Matplotlib, and nbformat.

Gabriel Tavernini, Elisabetta Fedele, Tiago Novello, Leonidas Guibas, Marc Pollefeys, and Francis Engelmann, *SuperFlex: Deformable Superquadrics for Point Cloud Decomposition*, ECCV 2026. Paper figures 1, 4, 6, 7, and 13 were re-exported with their labels intact. [Paper][paper] · [Project page][project]

[figures]: https://github.com/jpmaestrone/mva-gpgdl-superflex/tree/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/figures
[review]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/review-guide.md
[report]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/README.md
[replay]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/experiments/ssp/README.md
[lamp]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/lamp-baseline.md
[chair]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/data/chair-mesh-control.tsv
[rgb]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/data/rgb-fits.tsv
[checkpoints]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/data/chair-checkpoints.tsv
[controls]: https://github.com/jpmaestrone/mva-gpgdl-superflex/blob/67672ad95fcb362f7432c775ffe0748a605a42d0/docs/experiments/data/controls.tsv
[paper]: https://arxiv.org/abs/2607.01015v1
[project]: https://superflex3d.github.io/
