from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import serialization
import os

private_key = ed25519.Ed25519PrivateKey.generate()

private_bytes = private_key.private_bytes(
    encoding=serialization.Encoding.Raw,
    format=serialization.PrivateFormat.Raw,
    encryption_algorithm=serialization.NoEncryption(),
)

public_bytes = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.Raw, format=serialization.PublicFormat.Raw
)

with open("server_ed25519_private.key", "wb") as f:
    f.write(private_bytes)

os.chmod("server_ed25519_private.key", 0o600)

print("Server identity generated")
print("Public key:", public_bytes.hex())
