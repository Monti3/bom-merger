import pandas as pd
from pathlib import Path

# Ruta a la carpeta de BOMs
carpeta_boms = Path("boms")

# Buscar todos los .xlsx en la carpeta
archivos = list(carpeta_boms.glob("*.xlsx"))

if not archivos:
    print("⚠️ No BOMs found.")
    exit()

print("📦 BOMs found:")
for i, archivo in enumerate(archivos, start=1):
    print(f"{i}. {archivo.name}")

# Selección del modo
modo = input("\nModo:\n"
             "  a) 1 for each BOM\n"
             "  b) N for each BOM (same number for all)\n"
             "  c) Specific N for each BOM\n"
             "Select (a/b/c): ").strip().lower()

multiplicadores = {}

if modo == "a":
    for archivo in archivos:
        multiplicadores[archivo] = 1
elif modo == "b":
    n = int(input("Enter the same number for all BOM: "))
    for archivo in archivos:
        multiplicadores[archivo] = n
elif modo == "c":
    for archivo in archivos:
        n = int(input(f"Enter quantity for {archivo.name}: "))
        multiplicadores[archivo] = n
else:
    print("❌ Invalid mode.")
    exit()

dfs = []

for archivo in archivos:
    try:
        df = pd.read_excel(archivo)
        df.columns = [col.strip() for col in df.columns]
        
        columnas_necesarias = [
            "Quantity",
            "Comment",
            "Designator",
            "Footprint",
            "Value",
            "Manufacturer Part",
            "Manufacturer",
            "Supplier Part",
            "Supplier"
        ]
        
        if not all(col in df.columns for col in columnas_necesarias):
            print(f"⚠️ {archivo.name} doesn't have all necessary columns, skipping.")
            continue
        
        # Multiplicar cantidades por el factor elegido
        df["Quantity"] = df["Quantity"] * multiplicadores[archivo]
        
        # Guardar BOM individual como TXT para depuración
        txt_path = carpeta_boms / f"txt/{archivo.stem}_DEBUG.txt"
        df[columnas_necesarias].to_csv(txt_path, index=False, sep="\t")
        print(f"📝 saved TXT for debugging: {txt_path.name}")
        
        dfs.append(df[columnas_necesarias])
    
    except Exception as e:
        print(f"❌ Error reading {archivo.name}: {e}")

if dfs:
    combinado = pd.concat(dfs, ignore_index=True)
    
    # Agrupar por Supplier Part
    combinado = (
        combinado.groupby("Supplier Part", as_index=False)
        .agg({
            "Quantity": "sum",
            "Comment": "first",
            "Designator": lambda x: ",".join(sorted(set(",".join(x).split(",")))),
            "Footprint": "first",
            "Value": "first",
            "Manufacturer Part": "first",
            "Manufacturer": "first",
            "Supplier": "first"
        })
    )
    
    # Guardar BOM combinado en Excel
    salida_excel = carpeta_boms / "BOM_merged.xlsx"
    combinado.to_excel(salida_excel, index=False)
    
    # Guardar BOM combinado en TXT para depuración
    salida_txt = carpeta_boms / "BOM_merged_DEBUG.txt"
    combinado.to_csv(salida_txt, index=False, sep="\t")
    
    print(f"✅ merged BOM at: {salida_excel.name}")
    print(f"📝 BOM TXT for debugging: {salida_txt.name}")
else:
    print("⚠️ BOMs not found.")
