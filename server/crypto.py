import secrets

from cryptography.hazmat.primitives.asymmetric import x25519, ed25519

from cryptography.hazmat.primitives import serialization

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

# --------------------------------------------------
# X25519: key agreement
# --------------------------------------------------


def generate_x25519_keys():

    private_key = x25519.X25519PrivateKey.generate()

    public_key = private_key.public_key()

    public_bytes = public_key.public_bytes(
        encoding=serialization.Encoding.Raw, format=serialization.PublicFormat.Raw
    )

    return private_key, public_bytes


def calculate_shared_secret(private_key, peer_public_bytes):

    peer_public_key = x25519.X25519PublicKey.from_public_bytes(peer_public_bytes)

    shared_secret = private_key.exchange(peer_public_key)

    return shared_secret


# --------------------------------------------------
# Ed25519: server authentication
# --------------------------------------------------


def generate_ed25519_keys():

    private_key = ed25519.Ed25519PrivateKey.generate()

    public_key = private_key.public_key()

    public_bytes = public_key.public_bytes(
        encoding=serialization.Encoding.Raw, format=serialization.PublicFormat.Raw
    )

    return private_key, public_bytes


def sign_message(private_key, message):

    return private_key.sign(message)


def verify_signature(public_bytes, message, signature):

    public_key = ed25519.Ed25519PublicKey.from_public_bytes(public_bytes)

    public_key.verify(signature, message)

    return True


# --------------------------------------------------
# HKDF: derive directional session keys
# --------------------------------------------------


def derive_session_keys(shared_secret, session_id):

    if len(session_id) != 8:
        raise ValueError("Session ID must contain 8 bytes")

    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=64,
        salt=session_id,
        info=b"MiniVPN-v1 session keys",
    )

    key_material = hkdf.derive(shared_secret)

    client_to_server = key_material[:32]
    server_to_client = key_material[32:]

    return client_to_server, server_to_client


# --------------------------------------------------
# ChaCha20-Poly1305: authenticated encryption
# --------------------------------------------------


def make_nonce(sequence):

    if not 0 <= sequence <= 0xFFFFFFFF:
        raise ValueError("Sequence number out of range")

    return b"\x00" * 8 + sequence.to_bytes(4, "big")


def encrypt(key, sequence, plaintext, aad=b""):

    cipher = ChaCha20Poly1305(key)

    nonce = make_nonce(sequence)

    return cipher.encrypt(nonce, plaintext, aad)


def decrypt(key, sequence, ciphertext, aad=b""):

    cipher = ChaCha20Poly1305(key)

    nonce = make_nonce(sequence)

    return cipher.decrypt(nonce, ciphertext, aad)
