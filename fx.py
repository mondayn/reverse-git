import struct, zlib, os

def read_and_print_index(index_path=".git/index"):
    """Read and print the Git index file in a human-readable format."""
    with open(index_path, "rb") as f:
        data = f.read()

    sig, ver, n = struct.unpack("!4sLL", data[:12])
    assert sig == b"DIRC", f"Invalid index signature: {sig}"    
    off = 12
    entries = []
    for i in range(n):
        # Fixed header: 62 bytes
        header = data[off:off+62]
        ctime_s, ctime_n, mtime_s, mtime_n, dev, ino, mode, uid, gid, size, sha, flags = struct.unpack(
            "!LLLLLLLLLL20sH", header
        )
        off += 62
        if i>0: off -= 4

        path_end = data.find(b"\x00", off)
        path = data[off:path_end].decode("utf-8", errors="replace")
        off = path_end + 1
        pad = (8 - (off % 8)) % 8
        off += pad

        entries.append({
            'path': path,
            'sha': sha.hex(),
            'size': size,
            # 'ctime': ctime_s,
            'mtime': mtime_s
        })
    return entries

import zlib
def read_decompressed(sha):
    file = r'.\.git\objects' + os.sep + sha[:2] + os.sep + sha[2:]
    with open(file,"rb") as f:
        return zlib.decompress(f.read()) 