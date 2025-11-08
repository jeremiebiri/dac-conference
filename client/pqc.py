from pqcrypto.kem.ml_kem_512 import generate_keypair, encrypt, decrypt

def generate_keys():
    pk, sk = generate_keypair()
    return pk, sk

def encrypt_message(pk, message: bytes):
    ciphertext, shared_key = encrypt(pk)
    return ciphertext, shared_key

def decrypt_message(sk, ciphertext):
    message = decrypt(sk, ciphertext)
    return message
