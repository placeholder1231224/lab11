from Crypto.Random import get_random_bytes
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

path = input("Podaj sciezke do pliku: ")

with open(path, "rb") as file:
    data = file.read() # zczytywanie tekstu z podanego pliku w postaci bitów

key = get_random_bytes(32) # tworzenie losowego klucza
print(f"Klucz:\n{key}")

cipher = AES.new(key, AES.MODE_GCM) # inicjalizacja nowego szyfrowania

encrypted = cipher.encrypt(pad(data, AES.block_size)) # szyfrowanie, pad() pozwala na dopełnienie bloku bitów pustymi bitami (AES operuje na blokach 16 bitowych)

with open(path + ".enc", "wb") as file:
    file.write(encrypted) # zapisywanie pliku