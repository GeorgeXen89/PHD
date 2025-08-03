# McMasterDownloader

🔩 A lightweight Python tool for identifying ISO standard screws based on geometric input and retrieving the corresponding CAD model link from McMaster-Carr.

## 📦 Features

- Lookup by diameter, pitch, and length
- Matches against ISO standard screw dimensions
- Retrieves McMaster part number and direct URL
- Opens product page for manual STEP file download

## 📂 Folder Structure

```
McMasterDownloader/
├── data/
│   └── iso_screw_dimensions_with_mcmaster.csv
├── downloads/
├── lookup_screw.py
├── mcmaster_open_url.py
├── requirements.txt
└── README.md
```

## ▶️ How to Run

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Run the lookup tool:
```
python lookup_screw.py
```

3. Copy the McMaster URL and open/download the STEP file manually, or use:
```
python mcmaster_open_url.py
```

## 📌 Notes

- Requires manual Chrome login if using McMaster's CAD download
- Part numbers are preloaded for common M3–M12 ISO metric screws

## 🔧 Author

George Xenakis – 2025
