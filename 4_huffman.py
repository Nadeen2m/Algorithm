"""Huffman Coder using a min-heap. Usage: python 4_huffman.py [file]"""
import heapq, sys
from collections import Counter

def build_codes(data):
    heap = [(f, i, {s: ""}) for i, (s, f) in enumerate(Counter(data).items())]
    heapq.heapify(heap)
    if len(heap) == 1:
        return {s: "0" for s in heap[0][2]}
    i = len(heap)
    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)
        f2, _, b = heapq.heappop(heap)
        merged = {s: "0"+c for s, c in a.items()} | {s: "1"+c for s, c in b.items()}
        heapq.heappush(heap, (f1+f2, i, merged))
        i += 1
    return heap[0][2] if heap else {}

def compress(data):
    codes = build_codes(data)
    bits = "".join(codes[b] for b in data)
    pad = -len(bits) % 8
    bits += "0" * pad
    packed = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))
    return packed, codes, pad

def decompress(packed, codes, pad):
    bits = "".join(f"{b:08b}" for b in packed)
    bits = bits[:len(bits)-pad]
    rev, cur, out = {c: s for s, c in codes.items()}, "", bytearray()
    for bit in bits:
        cur += bit
        if cur in rev:
            out.append(rev[cur])
            cur = ""
    return bytes(out)

if __name__ == "__main__":
    data = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else b"this is an example of huffman coding " * 20
    packed, codes, pad = compress(data)
    assert decompress(packed, codes, pad) == data
    print(f"Original: {len(data)} bytes\nCompressed: {len(packed)} bytes (without code table)")
    if data:
        print(f"Saved: {100*(1-len(packed)/len(data)):.1f}%")
