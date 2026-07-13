"""TOTP (RFC 6238) secret generator, code generator, and provisioning-URI/QR helper.

Compatible with Google Authenticator, Authy, etc.
"""
import argparse

import pyotp


def generate_secret() -> str:
    return pyotp.random_base32()


def current_code(secret: str) -> str:
    return pyotp.TOTP(secret).now()


def verify_code(secret: str, code: str, window: int = 1) -> bool:
    return pyotp.TOTP(secret).verify(code, valid_window=window)


def provisioning_uri(secret: str, account_name: str, issuer: str = "CryptoVault") -> str:
    return pyotp.TOTP(secret).provisioning_uri(name=account_name, issuer_name=issuer)


def main():
    parser = argparse.ArgumentParser(description="CryptoVault TOTP (2FA) tool")
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("new", help="Generate a new TOTP secret + provisioning URI")
    gen.add_argument("account", help="Account label, e.g. user@example.com")
    gen.add_argument("--issuer", default="CryptoVault")

    code = sub.add_parser("code", help="Show the current 6-digit code for a secret")
    code.add_argument("secret")

    verify = sub.add_parser("verify", help="Verify a 6-digit code against a secret")
    verify.add_argument("secret")
    verify.add_argument("code")

    args = parser.parse_args()

    if args.command == "new":
        secret = generate_secret()
        uri = provisioning_uri(secret, args.account, args.issuer)
        print(f"Secret:  {secret}")
        print(f"URI:     {uri}")
        print("Add this secret to an authenticator app (Google Authenticator, Authy, ...)")
    elif args.command == "code":
        print(current_code(args.secret))
    elif args.command == "verify":
        ok = verify_code(args.secret, args.code)
        print("VALID" if ok else "INVALID")


if __name__ == "__main__":
    main()
