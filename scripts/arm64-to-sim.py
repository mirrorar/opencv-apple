#!/usr/bin/env python3
"""Retag an arm64 iOS-device static library as arm64 iOS-simulator.

Every object's LC_VERSION_MIN_IPHONEOS (16 bytes) is replaced by an
LC_BUILD_VERSION(platform=IOSSIMULATOR) (24 bytes). The objects have no
header slack, so the load commands grow and every file offset after them
shifts by `delta` -- chosen as a multiple of the largest section alignment
so no section's file offset becomes misaligned. Code/data bytes, symbols
and relocations are copied unchanged. Unknown load commands abort.

usage: arm64-to-sim.py <in.a> <outdir>   (writes <outdir>/NNNN/<name>.o, in order)
"""
import os, struct, sys

MH_MAGIC_64 = 0xFEEDFACF
LC_SEGMENT_64 = 0x19
LC_SYMTAB = 0x2
LC_DYSYMTAB = 0xB
LC_VERSION_MIN_IPHONEOS = 0x25
LC_BUILD_VERSION = 0x32
LC_DATA_IN_CODE = 0x29
LC_LINKER_OPTION = 0x2D
LC_LINKER_OPTIMIZATION_HINT = 0x2E
PLATFORM_IOSSIMULATOR = 7
MINOS = (14 << 16)          # 14.0
SDK = (14 << 16)            # 14.0


def ar_members(path):
    data = open(path, 'rb').read()
    assert data[:8] == b'!<arch>\n', 'not an ar archive'
    off = 8
    while off < len(data):
        hdr = data[off:off + 60]
        name = hdr[:16].decode().strip()
        size = int(hdr[48:58].decode().strip())
        body = data[off + 60: off + 60 + size]
        if name.startswith('#1/'):
            n = int(name[3:])
            name = body[:n].rstrip(b'\0').decode()
            body = body[n:]
        yield name, body
        off += 60 + size
        off += off & 1


def convert(obj):
    magic, cputype, _sub, filetype, ncmds, sizeofcmds, _flags, _res = struct.unpack_from('<8I', obj, 0)
    assert magic == MH_MAGIC_64 and cputype == 0x0100000C and filetype == 1, 'not an arm64 MH_OBJECT'
    hdr_end = 32
    lc_end = hdr_end + sizeofcmds

    # pass 1: max section alignment
    max_align = 3
    off = hdr_end
    for _ in range(ncmds):
        cmd, size = struct.unpack_from('<2I', obj, off)
        if cmd == LC_SEGMENT_64:
            nsects = struct.unpack_from('<I', obj, off + 64)[0]
            for i in range(nsects):
                align = struct.unpack_from('<I', obj, off + 72 + i * 80 + 52)[0]
                max_align = max(max_align, align)
        off += size
    unit = 1 << max_align
    delta = ((8 + unit - 1) // unit) * unit   # >= 8, alignment-preserving

    def sh(v):
        return v + delta if v >= lc_end else v

    out_cmds = bytearray()
    off = hdr_end
    found = False
    for _ in range(ncmds):
        cmd, size = struct.unpack_from('<2I', obj, off)
        raw = bytearray(obj[off:off + size])
        if cmd == LC_VERSION_MIN_IPHONEOS:
            raw = bytearray(struct.pack('<6I', LC_BUILD_VERSION, 24, PLATFORM_IOSSIMULATOR, MINOS, SDK, 0))
            found = True
        elif cmd == LC_SEGMENT_64:
            fileoff, filesize = struct.unpack_from('<2Q', raw, 40)
            if filesize:
                struct.pack_into('<Q', raw, 40, sh(fileoff))
            nsects = struct.unpack_from('<I', raw, 64)[0]
            for i in range(nsects):
                s = 72 + i * 80
                flags = struct.unpack_from('<I', raw, s + 64)[0]
                sect_off, _a, reloff, nreloc = struct.unpack_from('<4I', raw, s + 48)
                zerofill = (flags & 0xFF) in (0x1, 0xC, 0x12)
                if sect_off and not zerofill:
                    struct.pack_into('<I', raw, s + 48, sh(sect_off))
                if nreloc:
                    struct.pack_into('<I', raw, s + 56, sh(reloff))
        elif cmd == LC_SYMTAB:
            symoff, nsyms, stroff, strsize = struct.unpack_from('<4I', raw, 8)
            struct.pack_into('<4I', raw, 8, sh(symoff) if nsyms else symoff, nsyms,
                             sh(stroff) if strsize else stroff, strsize)
        elif cmd == LC_DYSYMTAB:
            f = list(struct.unpack_from('<18I', raw, 8))
            for o, n in ((6, 7), (8, 9), (10, 11), (12, 13), (14, 15), (16, 17)):
                if f[n]:
                    f[o] = sh(f[o])
            struct.pack_into('<18I', raw, 8, *f)
        elif cmd in (LC_DATA_IN_CODE, LC_LINKER_OPTIMIZATION_HINT):
            dataoff, datasize = struct.unpack_from('<2I', raw, 8)
            if datasize:
                struct.pack_into('<I', raw, 8, sh(dataoff))
        elif cmd == LC_LINKER_OPTION:
            pass
        else:
            raise SystemExit(f'unknown load command 0x{cmd:x}; refusing to guess')
        out_cmds += raw
        off += size
    assert found, 'no LC_VERSION_MIN_IPHONEOS'

    new_sizeofcmds = len(out_cmds)            # sizeofcmds + 8
    pad = delta - (new_sizeofcmds - sizeofcmds)
    header = bytearray(obj[:32])
    struct.pack_into('<I', header, 20, new_sizeofcmds)
    return bytes(header) + bytes(out_cmds) + b'\0' * pad + obj[lc_end:]


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    n = 0
    for i, (name, body) in enumerate(ar_members(src)):
        if name.startswith('__.SYMDEF'):
            continue
        d = os.path.join(outdir, f'{i:04d}')
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), 'wb') as f:
            f.write(convert(body))
        n += 1
    print(f'converted {n} objects')


if __name__ == '__main__':
    main()
