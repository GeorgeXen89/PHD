
import cadquery as cq
import sys
import csv
from pathlib import Path

def analyze_step_file(step_path):
    try:
        model = cq.importers.importStep(str(step_path))
        solid = model.val()

        volume_cm3 = solid.Volume() / 1000       # mm³ → cm³
        area_cm2 = solid.Area() / 100            # mm² → cm²

        faces = model.faces().vals()
        edges = model.edges().vals()

        num_faces = len(faces)
        num_edges = len(edges)

        bbox = solid.BoundingBox()
        x_len = bbox.xlen / 10  # mm → cm
        y_len = bbox.ylen / 10
        z_len = bbox.zlen / 10

        return {
            "STEP File": step_path.name,
            "Volume (cm³)": round(volume_cm3, 2),
            "Surface Area (cm²)": round(area_cm2, 2),
            "Num Faces": num_faces,
            "Num Edges": num_edges,
            "Length X (cm)": round(x_len, 2),
            "Length Y (cm)": round(y_len, 2),
            "Length Z (cm)": round(z_len, 2)
        }

    except Exception as e:
        print(f"❌ Error in {step_path.name}: {e}")
        return None

def main():
    folder = Path(".")
    step_files = list(folder.glob("*.STEP"))

    if not step_files:
        print("⚠️ No .STEP files found in this folder.")
        return

    results = []
    for step_file in step_files:
        print(f"🔍 Processing {step_file.name}...")
        res = analyze_step_file(step_file)
        if res:
            results.append(res)

    if results:
        output_csv = folder / "all_parts_summary.csv"
        with open(output_csv, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        print(f"✅ Summary saved to: {output_csv}")
    else:
        print("❌ No valid STEP files processed.")

if __name__ == "__main__":
    main()
