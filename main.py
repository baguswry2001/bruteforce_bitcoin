import os
import ecdsa
import hashlib
import base58
import requests
import time
import random
from colorama import init, Fore, Style
from tabulate import tabulate
import pyfiglet

init(autoreset=True)
n = 115792089237316195423570985008687907852837564279074904382605163141518161494337
def generate_from_private_key(private_key_bytes):
    private_key_int = int.from_bytes(private_key_bytes, "big")
    private_key_hex = private_key_bytes.hex()
    extended_key = b'\x80' + private_key_bytes
    checksum = hashlib.sha256(hashlib.sha256(extended_key).digest()).digest()[:4]
    wif = base58.b58encode(extended_key + checksum).decode()
    sk = ecdsa.SigningKey.from_string(private_key_bytes, curve=ecdsa.SECP256k1)
    vk = sk.verifying_key
    public_key_bytes = b'\x04' + vk.to_string()
    sha256_pk = hashlib.sha256(public_key_bytes).digest()
    ripemd160 = hashlib.new('ripemd160')
    ripemd160.update(sha256_pk)
    hashed_pk = ripemd160.digest()
    versioned_payload = b'\x00' + hashed_pk
    checksum_addr = hashlib.sha256(hashlib.sha256(versioned_payload).digest()).digest()[:4]
    full_payload = versioned_payload + checksum_addr
    address = base58.b58encode(full_payload).decode()
    return {
        "Angka mentahan": private_key_int,
        "Password hex": private_key_hex,
        "Password Wif": wif,
        "Publick key": public_key_bytes.hex(),
        "Alamat BTC": address
    }
def get_balance(address):
    try:
        url = f"https://mempool.space/api/address/{address}"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        # Saldo berada di funded_txo_sum
        balance = data.get("chain_stats", {}).get("funded_txo_sum", 0) / 1e8
        return balance
    except Exception as e:
        print(Fore.RED + f"[ERROR] Gagal cek saldo: {e}")
        return 0
def print_menu():
    print(Fore.GREEN + "Created by: bagus_wirayuda")
    print(Fore.YELLOW + pyfiglet.figlet_format("B T C", font="slant"))
    print(Fore.GREEN + "Peluang sangat kecil | gunakan mempool atau lainya untuk cek langsung")
    print(Fore.GREEN + "jika menemukan saldo, gunakan electrum, bitcoin atau trustwallet untuk mengamankan saldonya")
    print(Fore.RED + "Selamat mencoba, semoga beruntung!")
    
    print(Fore.CYAN + "="*50)
    print(Fore.GREEN + "Pilih mode:")
    print(Fore.CYAN + "1. Randomgenerate")
    print(Fore.CYAN + "2. Inputgenerate")
    print(Fore.CYAN + "3. Rangegenerate")
    print(Fore.CYAN + "="*50)
def Randomgenerate():
    print(Fore.MAGENTA + pyfiglet.figlet_format("MODE RANDOM", font="slant"))
    print(Fore.YELLOW + "Peringatan: Alamat di acak secara random, peluang menemukan saldo sangat kecil!")
    print(Fore.YELLOW + "Tekan Ctrl+C untuk keluar dari mode ini.\n")
    while True:
        private_key_bytes = os.urandom(32)
        data = generate_from_private_key(private_key_bytes)
        balance = get_balance(data["Alamat BTC"])
        print(Fore.BLUE + f"[CHECKING] {data['Alamat BTC']} => Saldo: {balance} BTC")
        time.sleep(random.randint(1,3))
        if balance > 0:
            print(Fore.GREEN + "\n=== FOUND BALANCE! ===")
            print(tabulate([[k, v] for k, v in data.items()], headers=["Field", "Value"], tablefmt="fancy_grid"))
            print(Fore.YELLOW + f"Saldo: {balance} BTC")
            break
def Inputgenerate():
    print(Fore.MAGENTA + pyfiglet.figlet_format("MODE INPUT", font="slant"))
    print(Fore.YELLOW + f"Aturan: Masukkan private key dalam angka desimal (Valid: 1 - {n-1})")
    print(Fore.RED + "Peringatan: Jangan gunakan private key milik orang lain! Ketik 'exit' untuk keluar.\n")
    while True:
        user_input = input(Fore.CYAN + "Masukkan private key (angka desimal): ")
        if user_input.lower() == "exit":
            print(Fore.RED + "Keluar dari mode Inputgenerate.\n")
            break
        try:
            user_int = int(user_input)
            if not (1 <= user_int < n):
                print(Fore.RED + f"Private key tidak valid! Harus 1 sampai {n-1}.")
                continue
            private_key_bytes = user_int.to_bytes(32, 'big')
            data = generate_from_private_key(private_key_bytes)
            balance = get_balance(data["Alamat BTC"])
            print(Fore.GREEN + "\n=== HASIL ===")
            print(tabulate([[k, v] for k, v in data.items()], headers=["Field", "Value"], tablefmt="fancy_grid"))
            print(Fore.YELLOW + f"Saldo: {balance} BTC\n")
        except ValueError:
            print(Fore.RED + "Input tidak valid! Masukkan angka desimal atau 'exit'.")
def Rangegenerate():
    print(Fore.MAGENTA + pyfiglet.figlet_format("MODE RANGE", font="slant"))
    print(Fore.YELLOW + f"Aturan: Angka valid 1 - {n-1})")
    while True:
        try:
            start_input = input(Fore.CYAN + "Masukkan awal range private key: ")
            if start_input.lower() == "exit":
                print(Fore.RED + "Keluar dari mode Rangegenerate.\n")
                break
            end_input = input(Fore.CYAN + "Masukkan akhir range private key: ")
            if end_input.lower() == "exit":
                print(Fore.RED + "Keluar dari mode Rangegenerate.\n")
                break
            start = int(start_input)
            end = int(end_input)
            if start < 1 or end >= n or start > end:
                print(Fore.RED + f"Range tidak valid! Harus 1 <= awal <= akhir < {n}.")
                continue
            for num in range(start, end+1):
                private_key_bytes = num.to_bytes(32, 'big')
                data = generate_from_private_key(private_key_bytes)
                balance = get_balance(data["Alamat BTC"])
                print(Fore.BLUE + f"[CHECKING] {data['Alamat BTC']} => Saldo: {balance} BTC")
                time.sleep(random.randint(1,3))
                if balance > 0:
                    print(Fore.GREEN + "\n=== FOUND BALANCE! ===")
                    print(tabulate([[k, v] for k, v in data.items()], headers=["Field", "Value"], tablefmt="fancy_grid"))
                    print(Fore.YELLOW + f"Saldo: {balance} BTC\n")
            print(Fore.YELLOW + "\nSelesai cek range. Masukkan range baru atau ketik 'exit' untuk keluar.\n")
        except ValueError:
            print(Fore.RED + "Input tidak valid! Masukkan angka desimal atau 'exit'.")
print_menu()
mode = input(Fore.CYAN + "Pilih mode (1/2/3): ")

if mode == "1":
    Randomgenerate()
elif mode == "2":
    Inputgenerate()
elif mode == "3":
    Rangegenerate()
else:
    print(Fore.RED + "Mode tidak dikenal! Silakan pilih 1, 2, atau 3.")


