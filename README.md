# CryptoVault

Dosya şifreleme ve iki faktörlü kimlik doğrulama (2FA/TOTP) için basit bir Python araç seti.

## Özellikler

- **File Encryptor**: Master parola ile PBKDF2 (480.000 iterasyon, SHA-256) key derivation + Fernet (AES-128-CBC + HMAC) kullanarak dosyaları şifreler/çözer. Her dosya için rastgele salt üretilir.
- **TOTP Tool**: RFC 6238 uyumlu 2FA kod üretici/doğrulayıcı — Google Authenticator, Authy gibi uygulamalarla uyumlu secret ve QR provisioning URI üretir.

## Kurulum

```bash
git clone https://github.com/GRoWNLie/CryptoVault.git
cd CryptoVault
pip install -r requirements.txt
```

## Kullanım

### Dosya Şifreleme

```bash
python -m cryptovault.file_encryptor encrypt gizli.txt
# -> gizli.txt.cvault üretir, master parola sorar

python -m cryptovault.file_encryptor decrypt gizli.txt.cvault
# -> gizli.txt üretir
```

### TOTP (2FA)

```bash
# Yeni secret üret
python -m cryptovault.totp_tool new baran@example.com

# Anlık 6 haneli kodu göster
python -m cryptovault.totp_tool code <SECRET>

# Kullanıcının girdiği kodu doğrula
python -m cryptovault.totp_tool verify <SECRET> 123456
```

## Güvenlik Notları

- Master parola asla diskte saklanmaz; her seferinde `getpass` ile gizli olarak istenir.
- Şifreli dosyalar `salt + Fernet-token` formatında saklanır, salt her şifrelemede yeniden üretilir.
- TOTP secret'ları güvenli bir şekilde saklayın (bu araç secret'ı diske yazmaz, sadece ekrana basar).

## Proje Yapısı

```
CryptoVault/
├── cryptovault/
│   ├── crypto_utils.py    # PBKDF2 + Fernet şifreleme çekirdeği
│   ├── file_encryptor.py  # Dosya şifreleme CLI
│   └── totp_tool.py       # TOTP (2FA) CLI
├── requirements.txt
└── README.md
```

## Lisans

MIT
