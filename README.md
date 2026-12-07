# SuperFlex paper presentation

Juan Carlos Prietto and Juan Pedro Maestrone, MVA Geometry Processing and Geometric Deep Learning.

- **V2** · [Beamer source](SuperFlex_talk.tex) · [PDF](SuperFlex_talk.pdf)
- **Frozen v1** at `0a7cdba916bf71ac22ea038da823003d9fea6c20` · [Beamer source](https://github.com/JuanCarlosPrieto/SuperFlex_Presentation/blob/0a7cdba916bf71ac22ea038da823003d9fea6c20/SuperFlex_talk.tex) · [PDF](https://github.com/JuanCarlosPrieto/SuperFlex_Presentation/blob/0a7cdba916bf71ac22ea038da823003d9fea6c20/SuperFlex_talk.pdf)

V2 has 16 timed main slides for 19 minutes of rehearsal, a closing slide for questions, and backup slides for the 10-minute Q&A. Footer links open relevant appendix slides, where a return link leads back to the associated main slide. The frozen v1 remains available through the links above.

## Build with Tectonic

Run from the repository root.

```sh
tectonic SuperFlex_talk.tex
```

The slide assets are included in the repository. Speaker notes live in the Beamer source. To render a separate notes PDF, run the following and open `build/notes/texput.pdf`.

```sh
mkdir -p build/notes
printf '%s\n' '\def\SuperFlexNotes{}\input{SuperFlex_talk.tex}' | tectonic --outdir build/notes -
```

## Experiment provenance

The six PNGs in [assets/experiments](assets/experiments) are byte-for-byte copies of the published figures at experiment commit `67672ad95fcb362f7432c775ffe0748a605a42d0`. Our SSP runs used the released checkpoints for inference. [Published figures][figures] · [Reviewer guide][review] · [Experiment report][report] · [Replay commands][replay]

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

Gabriel Tavernini, Elisabetta Fedele, Tiago Novello, Leonidas Guibas, Marc Pollefeys, and Francis Engelmann, *SuperFlex: Deformable Superquadrics for Point Cloud Decomposition*, ECCV 2026. Figures 1, 4, 6, 7, and 13 were re-exported from the local paper PDF so the diagrams retain their labels and each slide can carry its own caption. [Paper][paper] · [Project page][project]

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
