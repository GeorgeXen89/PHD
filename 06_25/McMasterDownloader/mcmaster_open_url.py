
import webbrowser

# Αντικατάστησε με το επιθυμητό part number από lookup
part_number = "98093A436"

# Δημιουργία URL McMaster
url = f"https://www.mcmaster.com/{part_number}/"

# Άνοιγμα σε προεπιλεγμένο browser
print(f"Άνοιγμα συνδέσμου McMaster για Part Number {part_number}...")
webbrowser.open(url)
