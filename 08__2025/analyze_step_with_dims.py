
import cadquery as cq
import sys
import csv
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

        num_faces = len(faces)
        num_edges = len(edges)

        # Υπολογισμός bounding box
        bbox = solid.BoundingBox()
        x_len = bbox.xlen / 10  # mm → cm
        y_len = bbox.ylen / 10
        z_len = bbox.zlen / 10

        print(f"📦 Volume       : {volume_cm3:.2f} cm³")
        print(f"📐 Surface Area: {area_cm2:.2f} cm²")
        print(f"🧱 Faces        : {num_faces}")
        print(f"📏 Edges        : {num_edges}")
        print(f"📦 Dimensions   : {x_len:.2f} x {y_len:.2f} x {z_len:.2f} cm (X×Y×Z)")

        # Αποθήκευση αποτελεσμάτων σε CSV
        output_csv = Path(step_path).with_suffix(".csv")
        with open(output_csv, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "STEP File", "Volume (cm³)", "Surface Area (cm²)",
                "Num Faces", "Num Edges", "Length X (cm)", "Length Y (cm)", "Length Z (cm)"
            ])
            writer.writerow([
                Path(step_path).name, round(volume_cm3, 2), round(area_cm2, 2),
                num_faces, num_edges, round(x_len, 2), round(y_len, 2), round(z_len, 2)
            ])

        print(f"📁 Results saved to: {output_csv}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_step_with_dims.py <your_file.step>")
    else:
        analyze_step_file(sys.argv[1])
