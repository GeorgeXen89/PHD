
import cadquery as cq
from pathlib import Path

def convert_step_to_stl():
    folder = Path(".")
    step_files = list(folder.glob("*.step")) + list(folder.glob("*.STEP"))

    if not step_files:
        print("⚠️ No STEP files found.")
        return

    for step_path in step_files:
        try:
            print(f"🔄 Converting {step_path.name}...")
            model = cq.importers.importStep(str(step_path))
            solid = model.val()
            stl_path = step_path.with_suffix(".stl")
            cq.exporters.export(solid, str(stl_path))
            print(f"✅ Saved: {stl_path.name}")
        except Exception as e:
            print(f"❌ Failed on {step_path.name}: {e}")

if __name__ == "__main__":
    convert_step_to_stl()
