#!/usr/bin/env python3
"""DaVinci Learning Lab + Media Server — serves index.html and practice materials."""
import http.server
import json
import os
import urllib.parse
from pathlib import Path

LAB_DIR = Path(__file__).parent
MEDIA_VIDEO = LAB_DIR / "media-video"
MEDIA_MUSIC = LAB_DIR / "media-music"

def scan_media():
    """Scan media directories and return structured listing."""
    materials = {"video": [], "music": []}

    for mtype, base in [("video", MEDIA_VIDEO), ("music", MEDIA_MUSIC)]:
        if not base.exists():
            continue
        for cat_dir in sorted(base.iterdir()):
            if not cat_dir.is_dir():
                continue
            for f in sorted(cat_dir.iterdir()):
                if f.is_file():
                    rel = f.relative_to(LAB_DIR)
                    size_mb = f.stat().st_size / (1024 * 1024)
                    materials[mtype].append({
                        "name": f.stem[:60],
                        "category": cat_dir.name,
                        "size_mb": round(size_mb, 1),
                        "ext": f.suffix.lower(),
                        "path": str(rel).replace("\\", "/"),
                    })

    # Sort by size desc
    materials["video"].sort(key=lambda x: x["size_mb"], reverse=True)
    materials["music"].sort(key=lambda x: x["size_mb"], reverse=True)
    return materials


class LabHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(LAB_DIR), **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/api/materials":
            data = scan_media()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode())
            return

        if parsed.path == "/api/stats":
            data = scan_media()
            stats = {
                "video_count": len(data["video"]),
                "music_count": len(data["music"]),
                "video_size": sum(f["size_mb"] for f in data["video"]),
                "music_size": sum(f["size_mb"] for f in data["music"]),
            }
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(stats).encode())
            return

        if parsed.path == "/api/cards":
            cards_path = LAB_DIR / "cards.json"
            if cards_path.exists():
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                with open(cards_path, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'{"error":"cards.json not found"}')
            return

        # Serve static files
        super().do_GET()

    def log_message(self, format, *args):
        # Guard: args[0] may be HTTPStatus enum (not str) during 404 error handling
        if args and isinstance(args[0], str) and "/api/" in args[0]:
            return
        super().log_message(format, *args)


if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8795
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), LabHandler)
    server.daemon_threads = True
    print(f"🎬 DaVinci Lab + Media Server @ http://127.0.0.1:{port}")
    print(f"   📂 Video: {MEDIA_VIDEO}")
    print(f"   📂 Music: {MEDIA_MUSIC}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
        server.shutdown()
