# /// script
# requires-python = ">=3.11"
# dependencies = ["cryptography>=44"]
# ///
"""Tải Trlinh Studio, kiểm chữ ký, giải nén rồi chạy bộ cài. Dùng: uv run cai.py --ma <mã sau #ma= trong link>

Không kèm gì thêm: chỉ tải, giải nén ra thư mục tạm và nói sẽ cài những gì. Chưa cài, chưa đổi gì trên máy.
--dong-y      người dùng đã xem danh sách và đồng ý: cài.
--khoa-api    người dùng không có gói Claude trả phí: mở cửa sổ để họ tự nhập khoá API của họ (đi cùng --dong-y).
--dien-thoai  app đã cài rồi, chỉ làm lại bước nối điện thoại."""
import argparse
import base64
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

KENH = "https://raw.githubusercontent.com/TrLinh247/trlinh-studio/main"
KHOA_CONG = "qaou9NkVVg46PtFdCORO85pe8sWFrd67-O-1R6L-iyk"  # chỉ gói do người làm app ký mới qua được


def b64(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def tai(ten: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(f"{KENH}/{ten}", headers={"User-Agent": "trlinh-studio"}), timeout=60) as r:
        return r.read(60_000_000)


def lay_goi(ma: str) -> tuple[str, bytes]:
    dau, than, ky = tai("moi-nhat.txt").decode("ascii").strip().split(".")
    Ed25519PublicKey.from_public_bytes(b64(KHOA_CONG)).verify(b64(ky), f"{dau}.{than}".encode())
    t = json.loads(b64(than))
    if dau != "TLU1" or not re.fullmatch(r"\d+\.\d+\.\d+", t["ban"]) or t["file"] != f"goi-{t['ban']}.bin":
        raise InvalidSignature
    b = tai(t["file"])
    if hashlib.sha256(b).hexdigest() != t["sha"]:
        raise InvalidSignature
    return t["ban"], ChaCha20Poly1305(b64(ma)).decrypt(b[:12], b[12:], t["ban"].encode())


def giai_nen(goi: bytes, dich: Path) -> None:
    shutil.rmtree(dich, ignore_errors=True)
    with zipfile.ZipFile(io.BytesIO(goi)) as z:
        for i in z.infolist():
            p = i.filename.split("/")
            if p[0] != "Trlinh-Studio" or ".." in p or "\\" in i.filename or ":" in i.filename:
                raise ValueError("gói có đường dẫn lạ")
            if not i.is_dir():
                f = dich.joinpath(*p[1:])
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(z.read(i))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
    a = argparse.ArgumentParser()
    a.add_argument("--ma", required=True)
    a.add_argument("--dong-y", action="store_true")
    a.add_argument("--dien-thoai", action="store_true")
    a.add_argument("--khoa-api", action="store_true")
    a.add_argument("--thu", default="", help="chỉ để thử: cài vào thư mục này, không đụng Tailscale hay tự chạy")
    a.add_argument("--cong", default="")
    a = a.parse_args()
    if sys.platform != "win32":
        print("Trlinh Studio chỉ chạy trên Windows 10, 11.")
        return 1
    if not re.fullmatch(r"[A-Za-z0-9_-]{43}", a.ma):
        print("Mã trong link không đủ. Chép lại cả link, gồm phần sau #ma=")
        return 1
    try:
        ban, goi = lay_goi(a.ma)
    except InvalidTag:
        print("Mã trong link không đúng. Xin lại link từ người gửi.")
        return 1
    except (InvalidSignature, ValueError, KeyError):
        print("DỪNG: gói tải về không có chữ ký đúng của người làm app. Chưa cài gì.")
        return 1
    except OSError as e:
        print("Chưa tải được, kiểm tra mạng:", e)
        return 1
    dich = Path(tempfile.gettempdir()) / f"trlinh-studio-{ban}"
    giai_nen(goi, dich)
    print(f"Đã tải Trlinh Studio {ban}, chữ ký đúng. Mã nguồn đọc được ở: {dich}")
    lenh = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(dich / "cai-dat/cai-dat.ps1")]
    lenh += ["-DienThoai"] if a.dien_thoai else ["-DongY"] if a.dong_y else ["-Xem"]
    if a.khoa_api:
        lenh += ["-KhoaApi"]
    if a.thu:
        lenh += ["-Thu", a.thu]
    if a.cong:
        lenh += ["-Cong", a.cong]
    env = {k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}  # mở từ PowerShell 7 thì bản 5.1 bị nạp nhầm thư viện
    ma = subprocess.run(lenh, stdin=subprocess.DEVNULL, env=env).returncode
    if not ma and not a.dong_y and not a.dien_thoai:
        print("\nMới xem trước, chưa cài. Người dùng đồng ý thì chạy lại lệnh này, thêm --dong-y")
    if not ma and a.dong_y:
        shutil.rmtree(dich, ignore_errors=True)
    return ma


if __name__ == "__main__":
    sys.exit(main())
