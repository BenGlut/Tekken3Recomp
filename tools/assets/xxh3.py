"""xxh3.py: XXH3 64-bit (no seed) of 17 bytes or more, Python 3 standard library only. The engine names a picture of its second pack
format with it. The algorithm and its constants are xxHash's, by Yann Collet (BSD 2-Clause, https://github.com/Cyan4973/xxHash)."""
import struct

M = (1 << 64) - 1
P32_1, P32_2, P32_3 = 0x9E3779B1, 0x85EBCA77, 0xC2B2AE3D
P64_1, P64_2, P64_3 = 0x9E3779B185EBCA87, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9
P64_4, P64_5, PMX1 = 0x85EBCA77C2B2AE63, 0x27D4EB2F165667C5, 0x165667919E3779F9
SECRET = bytes.fromhex(
    'b8fe6c3923a44bbe7c01812cf721ad1cded46de983909 7db7240a4a4b7b3671fcb79e64eccc0e578825ad07dccff7221'
    'b8084674f743248ee03590e6813a264c3c2852bb91c300cb88d0658b1b532ea371644897a20df94e3819ef46a9deacd8'
    'a8fa763fe39c343ff9dcbbc7c70b4f1d8a51e04bcdb45931c89f7ec9d9787364eac5ac8334d3ebc3c581a0fffa1363eb'
    '170ddd51b7f0da49d316552629d4689e2b16be587d47a1fc8ff8b8d17ad031ce45cb3a8f95160428afd7fbcabb4b407e'.replace(' ', ''))

def word(b, at): return struct.unpack_from('<Q', b, at)[0]
def fold(a, b): p = a * b; return (p & M) ^ (p >> 64)
def mix16(data, at, s): return fold(word(data, at) ^ word(SECRET, s), word(data, at + 8) ^ word(SECRET, s + 8))
def avalanche(h):
    h ^= h >> 37; h = h * PMX1 & M
    return h ^ h >> 32

def stripe(acc, data, at, s):
    for i in range(8):
        value = word(data, at + 8 * i); key = value ^ word(SECRET, s + 8 * i)
        acc[i ^ 1] = (acc[i ^ 1] + value) & M
        acc[i] = (acc[i] + (key & 0xFFFFFFFF) * (key >> 32)) & M

def xxh3_64(data):
    n = len(data)
    if n <= 16: raise ValueError('17 bytes or more')
    if n <= 128:
        acc = n * P64_1 & M
        for k in range((n - 1) // 32, -1, -1):
            acc = (acc + mix16(data, 16 * k, 32 * k) + mix16(data, n - 16 * (k + 1), 32 * k + 16)) & M
        return avalanche(acc)
    if n <= 240:
        acc = n * P64_1 & M
        for i in range(8): acc = (acc + mix16(data, 16 * i, 16 * i)) & M
        end = mix16(data, n - 16, 136 - 17); acc = avalanche(acc)
        for i in range(8, n // 16): end = (end + mix16(data, 16 * i, 16 * (i - 8) + 3)) & M
        return avalanche((acc + end) & M)
    acc = [P32_3, P64_1, P64_2, P64_3, P64_4, P32_2, P64_5, P32_1]
    blocks = (n - 1) // 1024
    for b in range(blocks):
        for k in range(16): stripe(acc, data, b * 1024 + 64 * k, 8 * k)
        for i in range(8):
            acc[i] = ((acc[i] ^ acc[i] >> 47 ^ word(SECRET, 128 + 8 * i)) * P32_1) & M
    for k in range((n - 1 - 1024 * blocks) // 64): stripe(acc, data, blocks * 1024 + 64 * k, 8 * k)
    stripe(acc, data, n - 64, 192 - 64 - 7)
    out = n * P64_1 & M
    for i in range(4): out = (out + fold(acc[2 * i] ^ word(SECRET, 11 + 16 * i), acc[2 * i + 1] ^ word(SECRET, 19 + 16 * i))) & M
    return avalanche(out)
