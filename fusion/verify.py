"""Score a boundary JSON with the official ConStellaration problem: python verify.py {geometrical|simple_to_build} FILE..."""
import json, sys, time
from constellaration import problems
from constellaration.geometry import surface_rz_fourier as srf

PROBLEMS = {"geometrical": problems.GeometricalProblem, "simple_to_build": problems.SimpleToBuildQIStellarator}
problem = PROBLEMS[sys.argv[1]]()
for path in sys.argv[2:]:
    t = time.time()
    result = problem.evaluate(srf.SurfaceRZFourier.model_validate_json(open(path).read()))
    print(json.dumps(dict(file=path, **result.model_dump(), seconds=round(time.time() - t, 1))), flush=True)
