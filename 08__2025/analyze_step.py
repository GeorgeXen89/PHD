
import cadquery as cq
import sys
from pathlib import Path

def analyze_step_file(step_path):
    print(f"🔍 Analyzing file: {step_path}\n")
    try:
        model = cq.importers.importStep(step_path)
        solid = model.val()

        volume_cm3 = solid.Volume() / 1000       # mm³ → cm³
        area_cm2 = solid.Area() / 100            # mm² → cm²
       faces = model.faces().vals()
	edges = model.edges().vals()
	hole_faces = [f for f in faces if f.isCylindrical()]

	num_faces = len(faces)
	num_edges = len(edges)
	num_holes = len(hole_faces)

        num_holes = len(hole_faces)

        print(f"📦 Volume       : {volume_cm3:.2f} cm³")
        print(f"📐 Surface Area: {area_cm2:.2f} cm²")
        print(f"🧱 Faces        : {num_faces}")
        print(f"📏 Edges        : {num_edges}")
        print(f"🕳️ Estimated Holes: {num_holes}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_step.py <your_file.step>")
    else:
        analyze_step_file(sys.argv[1])
