from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import os

key = RSA.generate(2048) # generowanie klucza o dlugosci 2048 bitow

private_key = key.export_key() # klucz prywatny
public_key = key.publickey().export_key() # klucz publiczny

with open("private_key.txt", "wb") as file:
    file.write(private_key) # zapisywanie klucza prywatnego

with open("public_key.txt", "wb") as file:
    file.write(public_key) # zapisywanie klucza publicznego

path = input("Podaj sciezke do pliku: ")

with open(path, "rb") as file:
    data = file.read() # zczytywanie tekstu z podanego pliku w postaci bitów

hash = SHA256.new(data) # wygenerowanie hasha dla tekstu w bitach
signature = pkcs1_15.new(RSA.import_key(private_key)).sign(hash) # podpisanie pliku (tak naprawde potwierdzenie "posiadania hasha" pliku, przy zastosowaniu slabszego algorytmu hashowania mozna by podlozyc zlosliwy plik)

with open(path + ".sig", "wb") as file:
    file.write(signature) # zapisywanie podpisu