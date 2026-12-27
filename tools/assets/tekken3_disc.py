"""tekken3_disc.py: what is on the Tekken 3 (Europe, SCES-01237) disc, for the HD textures. Python 3, standard library only. No game data.
The image is read sector by sector (2352 bytes), so no large memory is taken. TEKKEN3.BNS has no header: the program holds 303
{sector, size} pairs at 0x80024400. Pictures are PlayStation TIM files, found by their header."""
import os, struct

TABLE, ENTRIES, LOAD = 0x80024400, 303, 0x80010000

class Disc:
    def __init__(self, source):
        """source: the .cue, or the data track's .bin. Raises ValueError with a sentence for the player."""
        path = source
        if source.lower().endswith('.cue'):
            with open(source, encoding='utf-8', errors='replace') as f:
                names = [line.split('"')[1] for line in f if line.strip().upper().startswith('FILE') and '"' in line]
            if not names: raise ValueError('The .cue file names no data track.')
            path = os.path.join(os.path.dirname(os.path.abspath(source)), names[0])
        self.f = open(path, 'rb')
        if self.sector(16)[1:6] != b'CD001': raise ValueError('This is not a PlayStation disc image with 2352-byte sectors.')
        root = self.sector(16)[156:190]
        folder = self.listing(*self.at(root))
        if 'TEKKEN3' not in folder: raise ValueError('This is not Tekken 3: the disc has no TEKKEN3 folder.')
        files = self.listing(*folder['TEKKEN3'])
        if 'SCES_012.37' not in files or 'TEKKEN3.BNS' not in files: raise ValueError('This is not the European Tekken 3 (SCES-01237).')
        self.files, self.exe, self.bns = files, self.extent(*files['SCES_012.37']), files['TEKKEN3.BNS']
        o = 0x800 + TABLE - LOAD
        self.table = [struct.unpack_from('<II', self.exe, o + 8 * i) for i in range(ENTRIES)]
        if any(self.table[i + 1][0] != self.table[i][0] + (self.table[i][1] + 2047) // 2048 for i in range(ENTRIES - 1)):
            raise ValueError('The archive table is not the expected one: another version of the game.')

    def sector(self, n):
        self.f.seek(n * 2352 + 24); return self.f.read(2048)
    def extent(self, lba, size): return b''.join(self.sector(lba + i) for i in range((size + 2047) // 2048))[:size]
    @staticmethod
    def at(record): return struct.unpack_from('<I', record, 2)[0], struct.unpack_from('<I', record, 10)[0]
    def listing(self, lba, size):
        data, i, out = self.extent(lba, size), 0, {}
        while i < len(data):
            n = data[i]
            if not n: i = (i // 2048 + 1) * 2048; continue
            name = data[i + 33:i + 33 + data[i + 32]].decode('latin1').split(';')[0]
            if name not in ('\0', '\1'): out[name] = self.at(data[i:i + n])
            i += n
        return out
    def member(self, i):
        sector, size = self.table[i]
        return self.extent(self.bns[0] + sector, size)

    def pictures(self, progress=None):
        """every picture of the disc: (member, stream, Tim), in the order found; member ENTRIES is the program; the pictures of one stream lie
        together on the disc. Three places: as it is or in a part of a list (blocks), in a packed stream, and in a packed stream that starts
        anywhere inside a member (the parts that hold code keep their pictures so): found by its first two bytes of picture, 10 00, after
        the control byte."""
        for i in range(ENTRIES + 1):
            if progress: progress(i, ENTRIES + 1)
            m = self.member(i) if i < ENTRIES else self.exe
            for k, b in enumerate(blocks(m)):
                for t in tims(b): yield i, k, t
            p = m.find(b'\x10\x00', 1)
            while p >= 0:
                r = unpack(m, p - 1, 0x100000)
                if r and len(r[0]) > 40 and r[0][:4] == b'\x10\0\0\0':
                    for t in tims(r[0]): yield i, -p, t
                p = m.find(b'\x10\x00', p + 1)

class Tim:
    """one picture: bits 4 / 8 / 16 / 24; palettes: list of tuples of 15-bit colours; place = (x, y) in video memory, w in 16-bit words;
    data = the bytes of the image block, as the game uploads them"""
    __slots__ = 'at bits palettes clut x y words h data end'.split()

def tim(data, at):
    """the TIM that starts at data[at], or None: every size of the header must agree"""
    n = len(data)
    if at + 20 > n or data[at:at + 4] != b'\x10\0\0\0': return None
    flags = struct.unpack_from('<I', data, at + 4)[0]
    if flags not in (0, 1, 2, 3, 8, 9): return None
    mode, o, t = flags & 7, at + 8, Tim()
    t.at, t.bits, t.palettes, t.clut = at, (4, 8, 16, 24)[mode], [], None
    if flags & 8:
        size, x, y, w, h = struct.unpack_from('<IHHHH', data, o)
        if size != 12 + w * h * 2 or not 0 < w <= 256 or not 0 < h <= 256 or x + w > 1024 or y + h > 512 or o + size > n: return None
        entries = 16 if mode == 0 else 256
        if w * h % entries: return None
        colours = struct.unpack_from('<%dH' % (w * h), data, o + 12)
        t.palettes = [colours[k:k + entries] for k in range(0, len(colours), entries)]; t.clut = (x, y, w, h); o += size
    if o + 12 > n: return None
    size, x, y, w, h = struct.unpack_from('<IHHHH', data, o)
    if not 0 < w <= 1024 or not 0 < h <= 512 or x + w > 1024 or y + h > 512: return None
    end = o + 12 + w * h * 2
    # a few pictures of the fighter choice state a wrong size, which the game never reads: taken when the picture fills its stream exactly
    if end > n or (o + size != end and not (at == 0 and end == n)): return None
    t.x, t.y, t.words, t.h, t.data, t.end = x, y, w, h, data[o + 12:end], end
    return t

def tims(data):
    """every TIM of a block of bytes, in order; they do not overlap"""
    at = data.find(b'\x10\0\0\0')
    while at >= 0:
        t = tim(data, at) if not at & 3 else None
        if t: yield t; at = data.find(b'\x10\0\0\0', t.end)
        else: at = data.find(b'\x10\0\0\0', at + 1)

def unpack(data, at=0, limit=0x200000):
    """the game's own packing, from data[at]: a control byte, 0 = end; its bits are taken from the low end until only the top marker is
    left; 1 = one byte as it is, 0 = two bytes, big-endian: 5 bits length (0 = 32), 11 bits distance back (0 = 2048).
    -> (bytes, end) or None when this is not a packed stream. Format as told by xan1242/Tek3Ex and psxports/Tekken3-xport (MIT)."""
    out, i, n = bytearray(), at, len(data)
    while i < n:
        control = data[i]; i += 1
        if control == 0: return bytes(out), i
        while control > 1:
            if control & 1:
                if i >= n: return None
                out.append(data[i]); i += 1
            else:
                if i + 2 > n: return None
                word = data[i] << 8 | data[i + 1]; i += 2
                length, back = word >> 11 or 32, word & 0x7FF or 2048
                if back > len(out): return None
                for _ in range(length): out.append(out[-back])
            control >>= 1
        if len(out) > limit: return None
    return None

def parts(data):
    """the {offset, size} list at the head of an archive member (u32 count, then count pairs), or None"""
    if len(data) < 12: return None
    count = struct.unpack_from('<I', data)[0]
    if not 0 < count <= 512 or 4 + 8 * count > len(data): return None
    pairs = [struct.unpack_from('<II', data, 4 + 8 * k) for k in range(count)]
    end = 4 + 8 * count
    for offset, size in pairs:
        if offset < end - 2048 or offset < 4 + 8 * count or offset + size > len(data): return None
        end = offset + size
    return pairs

def blocks(data, depth=0):
    """the member itself and everything in it: the parts of its lists and what its packed streams hold"""
    yield data
    if depth >= 4: return
    listed = parts(data)
    if listed:
        for offset, size in listed:
            if size: yield from blocks(data[offset:offset + size], depth + 1)
        return
    opened = unpack(data) if len(data) > 8 else None
    if opened and len(opened[0]) > 32 and opened[1] >= len(data) - 2048: yield from blocks(opened[0], depth + 1)
