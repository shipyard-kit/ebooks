#!/usr/bin/env python3
"""Upload built book artifacts (PDF / ZIP) to Google Drive.

Usage:
  python3 tools/upload_artifacts.py <slug> <file1> [file2 ...]

Environment:
  GDRIVE_SA_JSON             Service-account JSON (contents or path) with drive.file or drive scope
  GDRIVE_ACCESS_TOKEN        Optional OAuth access token (takes precedence over GDRIVE_SA_JSON)
  GDRIVE_OUTPUT_FOLDER_ID    Target parent Drive folder ID (uploads into <parent>/<slug>/)
  GDRIVE_OUTPUT_FOLDERS_JSON Optional JSON map {"<slug>": "<folder_id>"} overriding per-book target

If credentials or target folder ID are not configured, logs a notice and exits 0.
"""
from __future__ import annotations

import json
import mimetypes
import os
import sys
from pathlib import Path

import requests


DRIVE_FILES_API = "https://www.googleapis.com/drive/v3/files"
DRIVE_UPLOAD_API = "https://www.googleapis.com/upload/drive/v3/files"


def get_access_token() -> str | None:
    tok = os.environ.get("GDRIVE_ACCESS_TOKEN", "").strip()
    if tok:
        return tok
    sa = os.environ.get("GDRIVE_SA_JSON", "").strip()
    if not sa:
        return None
    info = json.loads(Path(sa).read_text(encoding="utf-8")) if os.path.exists(sa) else json.loads(sa)
    from google.oauth2 import service_account
    import google.auth.transport.requests as tr

    creds = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/drive"]
    )
    creds.refresh(tr.Request())
    return creds.token


def ensure_subfolder(tok: str, parent_id: str, name: str) -> str:
    headers = {"Authorization": f"Bearer {tok}"}
    q = (
        f"name = '{name}' and '{parent_id}' in parents "
        "and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    )
    r = requests.get(
        DRIVE_FILES_API,
        headers=headers,
        params={"q": q, "fields": "files(id,name)", "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"},
        timeout=30,
    )
    r.raise_for_status()
    files = r.json().get("files", [])
    if files:
        return files[0]["id"]
    meta = {
        "name": name,
        "mimeType": "application/vnd.google-apps.folder",
        "parents": [parent_id],
    }
    cr = requests.post(
        DRIVE_FILES_API,
        headers={**headers, "Content-Type": "application/json"},
        params={"fields": "id", "supportsAllDrives": "true"},
        json=meta,
        timeout=30,
    )
    cr.raise_for_status()
    return cr.json()["id"]


def upload_file(tok: str, folder_id: str, path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    boundary = "ebooks_artifact_upload_boundary"
    meta = json.dumps({"name": path.name, "parents": [folder_id]}, ensure_ascii=False).encode("utf-8")
    data = path.read_bytes()
    body = (
        f"--{boundary}\r\n"
        "Content-Type: application/json; charset=UTF-8\r\n\r\n"
    ).encode("utf-8") + meta + (
        f"\r\n--{boundary}\r\n"
        f"Content-Type: {mime}\r\n\r\n"
    ).encode("utf-8") + data + f"\r\n--{boundary}--\r\n".encode("utf-8")

    r = requests.post(
        DRIVE_UPLOAD_API,
        headers={
            "Authorization": f"Bearer {tok}",
            "Content-Type": f"multipart/related; boundary={boundary}",
        },
        params={"uploadType": "multipart", "fields": "id,webViewLink", "supportsAllDrives": "true"},
        data=body,
        timeout=600,
    )
    r.raise_for_status()
    info = r.json()
    return info.get("webViewLink") or info.get("id", "")


def resolve_target_folder(tok: str, slug: str) -> str | None:
    per_book_raw = os.environ.get("GDRIVE_OUTPUT_FOLDERS_JSON", "").strip()
    if per_book_raw:
        mapping = json.loads(per_book_raw)
        if slug in mapping and mapping[slug]:
            return str(mapping[slug])
    root_folder = os.environ.get("GDRIVE_OUTPUT_FOLDER_ID", "").strip()
    if not root_folder:
        return None
    return ensure_subfolder(tok, root_folder, slug)


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: upload_artifacts.py <slug> <file1> [file2 ...]", file=sys.stderr)
        return 2
    slug = sys.argv[1]
    paths = [Path(p) for p in sys.argv[2:] if Path(p).is_file()]
    if not paths:
        print(f"drive-archive: no files to upload for {slug}")
        return 0
    tok = get_access_token()
    if not tok:
        print(f"drive-archive: GDRIVE_SA_JSON not configured; skipping Drive upload for {slug}")
        return 0
    folder_id = resolve_target_folder(tok, slug)
    if not folder_id:
        print(f"drive-archive: GDRIVE_OUTPUT_FOLDER_ID not configured; skipping Drive upload for {slug}")
        return 0
    for p in paths:
        link = upload_file(tok, folder_id, p)
        print(f"drive-archive: uploaded {p.name} ({p.stat().st_size} B) -> {link}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
