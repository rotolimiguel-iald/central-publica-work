// RFC 1321. Zenodo publishes MD5 checksums for deposited files.
const shifts = [
  [7, 12, 17, 22], [5, 9, 14, 20], [4, 11, 16, 23], [6, 10, 15, 21]
];
const constants = Uint32Array.from({ length: 64 }, (_, i) => Math.floor(2 ** 32 * Math.abs(Math.sin(i + 1))));

export function md5(bytes) {
  const input = new Uint8Array(bytes);
  const length = Math.ceil((input.length + 9) / 64) * 64;
  const padded = new Uint8Array(length);
  padded.set(input);
  padded[input.length] = 128;
  const words = new DataView(padded.buffer);
  words.setBigUint64(length - 8, BigInt(input.length) * 8n, true);
  let h0 = 0x67452301;
  let h1 = 0xefcdab89;
  let h2 = 0x98badcfe;
  let h3 = 0x10325476;

  for (let start = 0; start < length; start += 64) {
    let [a, b, c, d] = [h0, h1, h2, h3];
    for (let i = 0; i < 64; i++) {
      const round = i >>> 4;
      let mix;
      let word;
      switch (round) {
        case 0: mix = (b & c) | (~b & d); word = i; break;
        case 1: mix = (d & b) | (~d & c); word = (5 * i + 1) & 15; break;
        case 2: mix = b ^ c ^ d; word = (3 * i + 5) & 15; break;
        default: mix = c ^ (b | ~d); word = (7 * i) & 15;
      }
      const next = (a + mix + constants[i] + words.getUint32(start + word * 4, true)) | 0;
      const shift = shifts[round][i & 3];
      const rotated = (next << shift) | (next >>> (32 - shift));
      a = d;
      d = c;
      c = b;
      b = (b + rotated) | 0;
    }
    h0 = (h0 + a) | 0;
    h1 = (h1 + b) | 0;
    h2 = (h2 + c) | 0;
    h3 = (h3 + d) | 0;
  }
  const digest = new DataView(new ArrayBuffer(16));
  [h0, h1, h2, h3].forEach((value, index) => digest.setUint32(index * 4, value, true));
  return hex(digest.buffer);
}

export function hex(bytes) {
  return Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, '0')).join('');
}
