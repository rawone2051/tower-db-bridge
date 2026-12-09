import json

import sqlite3

from pathlib import Path

from http.server import BaseHTTPRequestHandler, HTTPServer

from urllib.parse import urlparse, parse qs

# Reads directly from your untouched phone storage folder

TWR_FOLDER_PATH = Path("/sdcard/Tower/TWR")

SECRET_KEY = "tower_secret_2026"

def lookup tower (mcc: str, mnc: str, lac: int, cid: int):

mccmnc_path = TWR_FOLDER_PATH / "MCCMNC.db"

if not mccmnc path.exists():

return {"error": f"Database file MCCMNC.db not found at {mccmnc_path}"}

conn = sqlite3.connect(f"file: {mccmnc path}?mode=ro", uri=True)

cursor = conn.cursor()

cursor.execute("SELECT circle, operator FROM mcc mnc WHERE mcc=? AND mnc=?", (mcc, mnc))

result = cursor.fetchone()

conn.close()

if not result:

return {"error": "MCC-MNC not found in MCCMNC.db"}
circle, operator = result

db filename = f"{mcc}-{mnc}.db"

db path = TWR_FOLDER_PATH / db filename

if not db path.exists():

return {"error": f"Database file {db filename} not found"}

conn = sqlite3.connect(f"file: {db_path}?mode=ro", uri=True)

cursor = conn.cursor()

cursor.execute(

)

"SELECT address, lat, long, azimuth, beam width FROM Data WHERE lac=? AND cid=?",

(lac, cid)

row = cursor.fetchone()

conn.close()

if not row:

return {"error": "Tower not found for given LAC and CID"}

address, lat, lon, azimuth, beam width = row

return {

"address": address,

"lat": float(lat),

"lon": float(lon),

"azimuth": int (float(azimuth)),

"beam width": beam width,

"operator": operator,
  }

"circle": circle

class RequestHandler(BaseHTTPRequestHandler):

def do GET(self):

parsed urlparse(self.path)

params = parse qs (parsed.query)

if params.get("key", [""]) [0] != SECRET_KEY:

self.send response (403)

self.end headers()

self.wfile.write(b'{"error": "Unauthorized"}')

return

try:

mcc = params["mcc"][0]

mnc params["mnc"][0]

lac int(params["lac"][0])

cid = int(params["cid"][0])

payload lookup tower (mcc, mnc, lac, cid)

except Exception as exc:

payload = {"error": str(exc)}

self.send response (200)

self.send header("Content-Type", "application/json")

self.end headers()

self.wfile.write(json.dumps(payload, default=str).encode("utf-8"))
File

Edn

View

Delly

Chen

800005->

AZUPS

H1-

BIS田梅

def log message(self, format, *args):

return

if_name == "__main__":

print(f"Serving read-only TWR folder: {TWR_FOLDER_PATH} on http://0.0.0.0:8080")

HTTPServer(("0.0.0.0", 8080), RequestHandler).serve forever()
