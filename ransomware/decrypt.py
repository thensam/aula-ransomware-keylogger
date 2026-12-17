import os
from cryptography.fernet import Fernet


def loadKey():
    return open("generatedKey.key", "rb").read()


def decryptFile(files, key):
    f = Fernet(key)
    with open(files, "rb") as file:
        data = file.read()
        decryptedData = f.decrypt(data)
        with open(files, "wb") as file:
            file.write(decryptedData)


def findFiles(dir):
    list = []
    for root, _, files in os.walk(dir):
        for name in files:
            path = os.path.join(root, name)
            if name != "ransomware.py" and not name.endswith(".key"):
                list.append(path)
        return list


def main():
    key = loadKey()
    files = findFiles("test")
    for files in files:
        decryptFile(files, key)
        print("decrypted")


if __name__ == "__main__":
    main()
