## Lab 03: SHA-256 and Four-Leaf Merkle Trees

### Overview
Demonstrates SHA-256 determinism and the avalanche effect on text files, verifies byte-level parity with Linux `sha256sum`, and constructs a balanced 4-leaf Merkle Tree.

### Commands to Run
```bash
cd Lab_03_SHA256_and_Merkle_Trees
python3 solution.py --text "Certificate: C-001"
sha256sum hash_sample.txt
```

### Viva Questions & Answers
1. **Why is a digest not encryption?**  
   No secret decryption key exists, and cryptographic hash functions are one-way functions not designed to recover the original input.
2. **Does a block hash authenticate an issuer?**  
   No. Hashes only commit to byte sequences; authentication requires a trusted issuer key and digital signature.
3. **What does an extra newline do?**  
   It adds an extra byte (`\n`) to the file, completely changing the resulting SHA-256 digest.

---
