#!/usr/bin/env python3
"""
ROBERTS GOLF - importación histórica segura desde Roberts domingos.xlsm.
Instalación: python -m pip install firebase-admin openpyxl
Uso: GOOGLE_APPLICATION_CREDENTIALS=/ruta/service-account.json python scripts/import_roberts_excel.py "/ruta/Roberts domingos.xlsm"
No escribe ni modifica players/rounds/transactions. Crea un archivo histórico aislado e idempotente.
"""
import argparse, datetime, hashlib, json, math, os, re, sys
from pathlib import Path
import openpyxl
import firebase_admin
from firebase_admin import credentials, firestore

BATCH_ID = os.environ.get("ROBERTS_IMPORT_BATCH", "roberts-excel-original-2026-12-28-v1")
ADMIN_PROJECT = os.environ.get("GOOGLE_CLOUD_PROJECT", "app-golf-99386")
PAR_DEFAULT = [4,5,4,3,4,5,3,4,4,4,4,3,5,4,3,5,3,4]

def clean(v):
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.isoformat()
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return None
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    return str(v)

def safe_id(s):
    return re.sub(r"[^A-Za-z0-9_-]+", "_", str(s)).strip("_")[:100] or "sheet"

def chunks(seq, size):
    for i in range(0, len(seq), size):
        yield i, seq[i:i+size]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workbook", help="Ruta del archivo Roberts domingos.xlsm")
    ap.add_argument("--project", default=ADMIN_PROJECT)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    path = Path(args.workbook)
    if not path.is_file():
        raise SystemExit(f"No se encontró el Excel: {path}")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    wb = openpyxl.load_workbook(path, data_only=False, keep_vba=True, read_only=False)
    cached = openpyxl.load_workbook(path, data_only=True, keep_vba=True, read_only=True)
    print(f"Archivo: {path.name}; SHA256: {digest}; hojas: {len(wb.sheetnames)}")
    print("Hojas:", ", ".join(wb.sheetnames))
    cards, players, sheet_chunks = [], [], []
    for sheet_index, name in enumerate(wb.sheetnames):
        ws, cv = wb[name], cached[name]
        max_row, max_col = ws.max_row, ws.max_column
        rows = []
        for r in range(1, max_row + 1):
            rows.append([clean(ws.cell(r,c).value) for c in range(1,max_col+1)])
        for offset, part in chunks(rows, 35):
            sheet_chunks.append({
                "id": f"{safe_id(name)}_r{offset+1:05d}",
                "sheet": name, "sheetIndex": sheet_index,
                "startRow": offset+1, "rows": part
            })
        if sheet_index < 6:
            continue
        display_name = clean(cv.cell(1,1).value) or name
        hcp = clean(cv.cell(15,9).value)
        players.append({"sheet":name,"name":display_name,"handicapCalculated":hcp,
                        "previousHandicap":clean(cv.cell(2,3).value),
                        "sourceSheetIndex":sheet_index})
        for r in range(8, max_row+1):
            dt = cv.cell(r,1).value
            if not isinstance(dt, (datetime.datetime, datetime.date)):
                continue
            score = [clean(cv.cell(r,c).value) for c in list(range(2,11))+list(range(12,21))]
            if not any(isinstance(x,(int,float)) for x in score):
                continue
            adjusted = [clean(cv.cell(r+1,c).value) for c in list(range(2,11))+list(range(12,21))] if r+1<=max_row else []
            cards.append({
                "id": f"{safe_id(name)}_{r:05d}", "playerSheet":name,
                "playerName":display_name, "date":clean(dt),
                "scores":score, "adjustedScores":adjusted,
                "frontTotal":clean(cv.cell(r,11).value),
                "backTotal":clean(cv.cell(r,21).value),
                "total":clean(cv.cell(r,22).value),
                "sourceRow":r, "sourceSheetIndex":sheet_index,
                "par":PAR_DEFAULT
            })
    manifest = {
        "batchId":BATCH_ID, "sourceFile":path.name, "sha256":digest,
        "projectId":args.project, "sheetCount":len(wb.sheetnames),
        "players":len(players), "cards":len(cards),
        "sheetChunks":len(sheet_chunks), "status":"prepared",
        "sourceSheets":wb.sheetnames
    }
    print(json.dumps({**manifest,"administrativeSheets":wb.sheetnames[:6]},ensure_ascii=False,indent=2))
    if args.dry_run:
        return
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        raise SystemExit("Falta GOOGLE_APPLICATION_CREDENTIALS apuntando al JSON de Firebase Admin SDK.")
    if not firebase_admin._apps:
        cred = credentials.Certificate(os.environ["GOOGLE_APPLICATION_CREDENTIALS"])
        firebase_admin.initialize_app(cred, {"projectId":args.project})
    db = firestore.client()
    root = db.collection("legacyImportBatches").document(BATCH_ID)
    root.set({**manifest,"status":"importing","startedAt":firestore.SERVER_TIMESTAMP}, merge=True)
    # Todos los documentos quedan en colecciones legacy separadas; no reemplaza datos operativos.
    for offset, group in chunks(sheet_chunks, 400):
        batch = db.batch()
        for item in group:
            doc_id=item.pop("id")
            batch.set(root.collection("sheetChunks").document(doc_id), item)
        batch.commit()
        print(f"Hojas archivadas: {min(offset+len(group),len(sheet_chunks))}/{len(sheet_chunks)}")
    for offset, group in chunks(players, 400):
        batch=db.batch()
        for item in group:
            batch.set(db.collection("legacyPlayers").document(BATCH_ID+"_"+safe_id(item["sheet"])), item)
        batch.commit()
        print(f"Jugadores archivados: {min(offset+len(group),len(players))}/{len(players)}")
    for offset, group in chunks(cards, 400):
        batch=db.batch()
        for item in group:
            batch.set(db.collection("legacyCards").document(BATCH_ID+"_"+item["id"]), item)
        batch.commit()
        print(f"Tarjetas archivadas: {min(offset+len(group),len(cards))}/{len(cards)}")
    root.set({"status":"imported","completedAt":firestore.SERVER_TIMESTAMP,
              "importedCards":len(cards),"importedPlayers":len(players),
              "importedSheetChunks":len(sheet_chunks)}, merge=True)
    print("IMPORTACIÓN HISTÓRICA TERMINADA. Datos operativos existentes no fueron modificados.")

if __name__ == "__main__":
    main()
