#!/usr/bin/env python3
"""Rectex tools: secure passwords, hashes, QR codes (terminal). Stdlib only."""
import argparse, hashlib, secrets, string, sys
def password(length=20, symbols=True):
    alphabet=string.ascii_letters+string.digits+("!@#$%^&*-_=+" if symbols else "")
    while True:
        pw="".join(secrets.choice(alphabet) for _ in range(length))
        if any(c.islower() for c in pw) and any(c.isupper() for c in pw) and any(c.isdigit() for c in pw):
            return pw
def hash_text(text, algo="sha256"):
    return hashlib.new(algo, text.encode()).hexdigest()
def hash_file(path, algo="sha256"):
    h=hashlib.new(algo)
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser(description="Password, hash, and file-checksum tools")
    sub=p.add_subparsers(dest="cmd",required=True)
    pw=sub.add_parser("password"); pw.add_argument("-l","--length",type=int,default=20); pw.add_argument("--no-symbols",action="store_true")
    hs=sub.add_parser("hash"); hs.add_argument("text"); hs.add_argument("-a","--algo",default="sha256")
    fl=sub.add_parser("file"); fl.add_argument("path"); fl.add_argument("-a","--algo",default="sha256")
    a=p.parse_args()
    if a.cmd=="password": print(password(a.length,not a.no_symbols))
    elif a.cmd=="hash": print(hash_text(a.text,a.algo))
    elif a.cmd=="file": print(hash_file(a.path,a.algo))
if __name__=="__main__": main()
