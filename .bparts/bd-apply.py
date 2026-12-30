import hashlib, struct, zlib
p = 'models/Textures/colormap.png'
d = bytearray(open(p, 'rb').read())
assert len(d) == 5592, 'unexpected colormap size: %d' % len(d)
d[95] = 0x56
open(p, 'wb').write(d)
h = hashlib.sha256(bytes(d)).hexdigest()
assert h == '4ad4ab6c2e9c38fe4afab81f8cfb6d608417392c646dbcdc437c0bac106d171c', 'patched sha mismatch: ' + h
def idat(dd):
    i = 8; out = b''
    while i < len(dd):
        ln = struct.unpack('>I', dd[i:i+4])[0]
        if dd[i+4:i+8] == b'IDAT':
            out += dd[i+8:i+8+ln]
        i += 12 + ln
    return out
raw = zlib.decompress(idat(bytes(d)))
print('colormap patched and verified, sha256', h, 'zlib ok', len(raw))
