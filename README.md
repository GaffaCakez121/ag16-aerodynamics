# AG16 aerofoil performance

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#ag16) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

At 10.14°, interpolating lift and drag separately gives a predicted lift-to-drag ratio of 19.6 against 8.6 measured. The difference is concentrated in the drag estimate.

[Portfolio pages 17–21](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=17) · [Standalone study](study.pdf) · [Experimental polar](experiment.csv)

![AG16 | Experimental polars, RANS and mesh inspection](assets/technical/ag16.png)

## Reading the data

The polar was supplied with the coursework. Two STAR-CCM+ CSVs contain ten common incidences. The Nektar++ chapter is a geometry inspection only.

## Scope and limitations

The 30,000 Reynolds number surface runs and the approximately 300,000 polar must be interpreted separately.

## Reproduce the check

Interpolate the XFOIL polar at measured peak lift and compare two turbulence closures at matched angles.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [mesh (png)](assets/mesh.png)
- [detail (png)](assets/detail.png)
- [rans (png)](assets/rans.png)
- [drag (png)](assets/drag.png)
- [pressure (png)](assets/pressure.png)
- [pressure (png)](assets/technical/pressure.png)
- [mesh (png)](assets/technical/mesh.png)
- [rans (png)](assets/technical/rans.png)
