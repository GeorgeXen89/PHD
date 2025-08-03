
import pandas as pd

# Διαδρομή στο αρχείο CSV
CSV_PATH = "data/iso_screw_dimensions_with_mcmaster.csv"

# Συνάρτηση για εύρεση κοντινότερης τιμής
def find_closest(value, options):
    return min(options, key=lambda x: abs(x - value))

# Συνάρτηση για lookup βίδας
def lookup_screw(diameter, pitch, length):
    df = pd.read_csv(CSV_PATH)
    candidates = []

    for _, row in df.iterrows():
        std_d = row["Diameter_mm"]
        std_p = row["Pitch_mm"]
        lengths = list(map(int, row["Standard_Lengths_mm"].split(",")))

        if abs(diameter - std_d) <= 0.5 and abs(pitch - std_p) <= 0.25:
            best_length = find_closest(length, lengths)
            screw_name = f"{row['Nominal']}x{best_length}"
            part_number = row["McMaster_Part_Number"]
            mcmaster_url = f"https://www.mcmaster.com/{part_number}/"

            candidates.append({
                "Matched_Screw": screw_name,
                "Diameter (mm)": std_d,
                "Pitch (mm)": std_p,
                "Closest Length (mm)": best_length,
                "Part Number": part_number,
                "URL": mcmaster_url
            })

    return candidates

# Παράδειγμα χρήσης
if __name__ == "__main__":
    diameter = float(input("🔢 Δώσε διάμετρο (mm): "))
    pitch = float(input("🔢 Δώσε βήμα σπειρώματος (mm): "))
    length = float(input("🔢 Δώσε μήκος (mm): "))

    results = lookup_screw(diameter, pitch, length)

    if results:
        print("\n📌 Αποτελέσματα:")
        for res in results:
            for key, value in res.items():
                print(f"{key}: {value}")
            print("-" * 40)
    else:
        print("❌ Δεν βρέθηκε συμβατή βίδα.")
