#!/usr/bin/env python3
"""Week 03: use the same SHA-256 algorithm available as sha256sum on Linux."""
import argparse, hashlib, json
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
def merkle(leaves):
    row=[H(x.encode()) for x in leaves]
    while len(row)>1:
        if len(row)%2: row.append(row[-1])
        row=[H(bytes.fromhex(row[i])+bytes.fromhex(row[i+1])) for i in range(0,len(row),2)]
    return row[0]
p=argparse.ArgumentParser();p.add_argument('--text',default='Certificate: C-001');p.add_argument('--output',default='hash_sample.txt');args=p.parse_args()
s=args.text
Path(args.output).write_text(s,encoding='utf-8')
original=H(s.encode()); changed=H((s+'!').encode())
changed_bits=(int(original,16)^int(changed,16)).bit_count()
items=['issue C-001','issue C-002','revoke C-001','issue C-003']
print('TEXT:',repr(s),'SHA-256:',original)
print('ONE-CHAR CHANGE SHA-256:',changed)
print('DIFFERENT HASH BITS:',changed_bits,'out of 256')
print('TRANSACTIONS:',items)
print('MERKLE LEAVES:',len(items))
print('MERKLE ROOT:',merkle(items))
print('MERKLE ROOT AFTER EDIT:',merkle(items[:1]+['issue C-999']+items[2:]))
print('COMPARE the saved file with: sha256sum',args.output)
assert original!=changed and merkle(items)!=merkle(items[:1]+['issue C-999']+items[2:])
print('PASS: input changes change hashes and Merkle commitments.')
