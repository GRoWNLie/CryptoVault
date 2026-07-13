"""CLI for encrypting/decrypting files with a master password."""
import argparse
import getpass
import sys
from pathlib import Path

from cryptovault.crypto_utils import WrongPassword, decrypt_bytes, encrypt_bytes

EXT = ".cvault"


def encrypt_file(path: Path, password: str) -> Path:
    data = path.read_bytes()
    payload = encrypt_bytes(data, password)
    out_path = path.with_suffix(path.suffix + EXT)
    out_path.write_bytes(payload)
    return out_path


def decrypt_file(path: Path, password: str) -> Path:
    payload = path.read_bytes()
    data = decrypt_bytes(payload, password)
    if path.suffix == EXT:
        out_path = path.with_suffix("")
    else:
        out_path = path.with_suffix(path.suffix + ".dec")
    out_path.write_bytes(data)
    return out_path


def main():
    parser = argparse.ArgumentParser(description="CryptoVault file encryptor")
    sub = parser.add_subparsers(dest="command", required=True)

    enc = sub.add_parser("encrypt", help="Encrypt a file")
    enc.add_argument("file", type=Path)

    dec = sub.add_parser("decrypt", help="Decrypt a file")
    dec.add_argument("file", type=Path)

    args = parser.parse_args()

    if not args.file.exists():
        print(f"[!] File not found: {args.file}")
        sys.exit(1)

    password = getpass.getpass("Master password: ")

    if args.command == "encrypt":
        out = encrypt_file(args.file, password)
        print(f"[+] Encrypted -> {out}")
    else:
        try:
            out = decrypt_file(args.file, password)
        except WrongPassword as e:
            print(f"[!] {e}")
            sys.exit(1)
        print(f"[+] Decrypted -> {out}")


if __name__ == "__main__":
    main()
