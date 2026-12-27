# Run inside the nirmaan-ai folder:  python my_tests.py
import sys, tempfile, datetime as dt, numpy as np, cv2
sys.path.insert(0, ".")
from src.ml import detector
from src.ml.severity import evaluate_severity as sev, compute_waste_coverage as cover
from src.ml.clustering import dbscan_haversine_clustering as db, run_hotspot_clustering as hot
from src.ml.verification import verify_cleanup_images as verify
from src.engine.priority import compute_priority_score as prio, calculate_and_save_all_priorities as rank
from src.database.repository import Repository
from src.database.connection import init_db
detector.get_detector_model = lambda: (None, "opencv_saliency_demo")  # same detector as the slides

def test(name, run, ok=None):
    """ok=None means this invalid input SHOULD raise an error."""
    try:
        out = run(); passed = ok is not None and ok(out)
    except Exception as e:
        out = type(e).__name__; passed = ok is None
    print(f"{'PASS' if passed else 'FAIL'}  {name}: {str(out)[:90]}")

tmp = tempfile.mkdtemp()
def image(name, shapes, grey=110):
    a = np.ones((480, 640, 3), np.uint8) * grey
    for x, y, r, c in shapes: cv2.circle(a, (x, y), r, c, -1)
    cv2.imwrite(f"{tmp}/{name}", a); return f"{tmp}/{name}"
a = np.ones((480, 640, 3), np.uint8) * 120
cv2.circle(a,(200,200),30,(0,0,255),-1); cv2.circle(a,(400,250),25,(255,0,0),-1)
cv2.rectangle(a,(300,320),(360,370),(0,255,0),-1); three = f"{tmp}/three.jpg"; cv2.imwrite(three, a)
dirty = image("before.jpg", [(300,300,40,(0,0,255)), (200,250,35,(255,0,0))])
clean = image("after.jpg", [])
text = f"{tmp}/text.jpg"; open(text, "w").write("not an image")
old = (dt.datetime.now() - dt.timedelta(days=5)).strftime("%Y-%m-%d %H:%M:%S")

print("--- Priority")
test("valid", lambda: prio(95,85,"hazardous",old), lambda o: abs(o["final_score"]-86)<1)
test("severity as text", lambda: prio("high",85,"hazardous",old))
test("category None", lambda: prio(95,85,None,old))
print("--- Severity")
test("valid", lambda: sev(4,25,{},"plastic"), lambda o: "65.0" in str(o))
test("count as text", lambda: sev("many",25,{},"plastic"))
test("negative count", lambda: sev(-3,5,{},"paper"))
print("--- Clustering")
pts = np.array([[12.9352,77.6245],[12.9353,77.6246],[12.9354,77.6244],[12.9698,77.7500]])
test("valid", lambda: list(db(pts,200,2)), lambda o: o==[0,0,0,-1])
test("text coordinates", lambda: db(np.array([["a","b"],["c","d"]]),200,2))
test("empty input", lambda: list(db(np.empty((0,2)),200,2)), lambda o: o==[])
print("--- Detector")
test("valid", lambda: detector.detect_waste(three,"T1")["total_objects"], lambda o: o>=1)
test("missing file", lambda: detector.detect_waste("no.jpg","T1"))
test("text file", lambda: detector.detect_waste(text,"T1"))
print("--- Verification")
test("valid", lambda: verify(dirty,clean)["ai_verdict"], lambda o: o=="Approved")
test("after missing", lambda: verify(dirty,"no.jpg"))
test("after is text", lambda: verify(dirty,text))

print("--- Integration 1: detector + repository")
init_db(f"{tmp}/1.db"); R = Repository(f"{tmp}/1.db")
def flow(path):
    d = detector.detect_waste(path,"T2")
    s = sev(d["total_objects"], cover(path), d["detected_classes"], "plastic")
    i = R.create_report("T2",12.93,77.62,"Koramangala","plastic")
    R.save_severity(i,s["severity_level"],s["severity_score"],s["coverage_ratio"],s["factors"])
    return d["total_objects"], s["severity_level"], s["severity_score"], len(R.get_all_reports())
test("valid", lambda: flow(three), lambda o: o[3]==1)
for n, path in (("text file", text), ("missing file", "no.jpg")):
    before = len(R.get_all_reports()); test(n, lambda: flow(path)); print("      new rows stored:", len(R.get_all_reports())-before)

print("--- Integration 2: clustering + priority")
init_db(f"{tmp}/2.db"); E = Repository(f"{tmp}/2.db")
test("empty database", lambda: (hot(E), rank(E))[0], lambda o: not o)
for k in range(3): E.create_report(f"K{k}",12.9352+k*0.0001,77.6245,"Koramangala","plastic")
test("3 nearby reports", lambda: (hot(E), rank(E))[0], lambda o: len(o)==1)
test("weights= argument", lambda: rank(E, weights={"severity":1}), lambda o: True)
