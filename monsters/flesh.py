# Sculpts the monsters and writes ../source/art.blood. Run: python monsters/flesh.py
# art_base.blood is the art file they start from; the new bodies are in bodies2, b1, b2 and b3.
import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('redraw.py',encoding='utf-8').read())
r('left: i64, right: i64 }\n','left: i64, right: i64, high: Vec<f32>, skin: Vec<u8> }\n')
r('left: 0, right: 0 } }','left: 0, right: 0, high: [], skin: [] } }')
r('// Frame bits: walk A','''// 1 starts a body: the limbs and balls that follow melt into one skin, each raised by its last number. 0 ends it.
priv const ART_FUSE: u8 = 234

// Frame bits: walk A''')
r('''/// Lets the shape painted as row''','''/// Raises the skin of the body being built to height `h`, melting it into what is there.
@inline(never)
priv fn swell(mut im: Image, x: i64, y: i64, h: f32, c: u8) {
    if x < 0 || y < 0 || x >= im.w.to_i64() || y >= im.h.to_i64() { return }
    let i = y.to_u64() * im.w + x.to_u64()
    let old = im.high[i]
    if h > old { im.skin[i] = c }
    if x < im.left { im.left = x }
    if x > im.right { im.right = x }
    if y < im.top { im.top = y }
    if y > im.bottom { im.bottom = y }
    let near = clamp1(1.0 - fabs(h - old) / 2.6)
    im.high[i] = if old < -90.0 { h } else { (if h > old { h } else { old }) + near * near * 0.6 }
}

/// Paints the finished body: torn, veined skin under one hard light, black in the creases.
@overflow(wrap)
priv fn settle(mut im: Image) {
    let w = im.w.to_i64()
    let tall = im.h.to_i64()
    let z = zoom_of(im)
    let high = im.high.clone()
    let top = im.top
    let bottom = std.num.max(im.bottom + 1, top)
    let left = im.left
    let right = std.num.max(im.right + 1, left)
    for y in top..bottom {
        for x in left..right {
            let i = (y * w + x).to_u64()
            if high[i] < -90.0 { continue }
            let wx = x.to_f32() / z
            let wy = y.to_f32() / z
            // Sinew runs along ridges; pits break it up.
            let a = 1.0 - fabs(noise(wx * 0.55, wy * 0.4, 256, 61) - 0.5) * 4.0
            let b = noise(wx * 1.5, wy * 1.1, 256, 62)
            high[i] += clamp1(a) * 0.3 + b * 0.32
        }
    }
    for y in top..bottom {
        for x in left..right {
            let i = (y * w + x).to_u64()
            let h = high[i]
            if h < -90.0 { continue }
            let near: [f32; 4] = [h; 4]
            let deep: f32 = 0.0
            for k in 0..4 {
                let sx: i64 = if k == 0 { -1 } else if k == 1 { 1 } else { 0 }
                let sy: i64 = if k == 2 { -1 } else if k == 3 { 1 } else { 0 }
                for far in 0i64..3 {
                    let step = 1 + far * far * 2 + far
                    let px = x + sx * step
                    let py = y + sy * step
                    let v = if px < 0 || py < 0 || px >= w || py >= tall { -99.0 } else { high[(py * w + px).to_u64()] }
                    if v < -90.0 { v = h - step.to_f32() * 0.5 }
                    if far == 0 { near[k] = v } else { deep += std.num.max(v - h, -0.6) }
                }
            }
            let gx = (near[0] - near[1]) * z * 0.5
            let gy = (near[2] - near[3]) * z * 0.5
            let len = std.f32.sqrt(1.0 + gx * gx + gy * gy)
            let nx = gx / len
            let ny = gy / len
            let d = clamp1(nx * -0.56 + ny * -0.62 + 0.55 / len)
            let wx = x.to_f32() / z
            let wy = y.to_f32() / z
            let f = (0.17 + d * d * 0.8 + d * 0.48) * (1.0 - clamp1(deep * 0.1) * 0.8) * (1.12 - wy * 0.006)
            let c = im.skin[i]
            let base = pal(c)
            let stain = clamp1((cloud(wx * 0.9, wy * 0.9, 63) - 0.5) * 3.0)
            base = blend(base, 1.0 - stain * 0.5, 0x3A0C10, stain * 0.5, 0.0)
            if fabs(noise(wx * 0.3, wy * 0.22, 256, 64) - 0.5) < 0.018 { f *= 0.62 }
            let col = shade(base, std.f32.floor(f * 22.0 + (if (x + y) % 2 == 0 { 0.3 } else { 0.7 })) / 22.0)
            let wet = clamp1(d - 0.9) * 5.0
            if wet > 0.0 { col = blend(col, 1.0, 0xE8D8C8, wet * 0.6, 0.0) }
            let rim = clamp1(nx * 0.85 + ny * 0.2 - 0.5) * 0.9
            put(mut im, x, y, if rim > 0.0 { blend(col, 1.0, 0xB01C20, rim, 0.0) } else { col })
        }
    }
    im.high = []
    im.skin = []
}

/// Lets the shape painted as row''')
r('priv fn limb(mut im: Image, x0: f32, y0: f32, r0: f32, x1: f32, y1: f32, r1: f32, c: u8) {','priv fn limb(mut im: Image, x0: f32, y0: f32, r0: f32, x1: f32, y1: f32, r1: f32, c: u8, up: f32) {')
r('            if nx * nx + ny * ny <= 1.0 { plot(mut im, x, y, nx, ny, c, 0.0) }','            let m = nx * nx + ny * ny\n            if m > 1.0 { continue }\n            if im.high.len() > 0 { swell(mut im, x, y, std.f32.sqrt(1.0 - m) * r + up, c) } else { plot(mut im, x, y, nx, ny, c, 0.0) }')
r('v[6] * 0.25, c)\n            if op == PAIR','v[6] * 0.25, c, v[7] * 0.25)\n            if op == PAIR')
r('v[5] + dy, v[6] * 0.25, c) }\n','v[5] + dy, v[6] * 0.25, c, v[7] * 0.25) }\n')
r('                    v[5] * 0.25,\n                    c,\n','                    v[5] * 0.25,\n                    c,\n                    0.0,\n')
r('        if !on { continue }\n','''        if code == ART_FUSE {
            if v[1] > 0.0 {
                if !on { continue }
                im.high = Vec.filled(im.w * im.h, -99.0)
                im.skin = Vec.filled(im.w * im.h, 0)
                im.row += 1
                im.top = im.h.to_i64()
                im.bottom = 0
                im.left = im.w.to_i64()
                im.right = 0
            } else if im.high.len() > 0 {
                settle(mut im)
                let row = im.row
                cast(mut im, row, false)
            }
            continue
        }
        if !on { continue }
        if im.high.len() > 0 {
            let x = 32.0 + (v[1] - 32.0) * side + dx
            let far = 32.0 + (v[4] - 32.0) * side + dx
            limb(mut im, x, v[2] + dy, v[3] * 0.25, far, v[5] + dy, v[6] * 0.25, c, v[7] * 0.25)
            if op == PAIR { limb(mut im, 64.0 - x, v[2] + dy, v[3] * 0.25, 64.0 - far, v[5] + dy, v[6] * 0.25, c, v[7] * 0.25) }
            continue
        }
''')
def live(name,nxt,t):
    global s
    i,j=part(name,nxt); p=s[i:j]; k=p.index('    ART_WHEN, ART_DEAD,')
    s=s[:i]+'    // '+name+'\n'+rows(t)+p[k:]+s[j:]
for f in ('bodies2','kit','b1','b2','b3'): exec(open(f'{f}.py',encoding='utf-8').read())
i=s.index('ART_SCRIPTS: [u8; '); a=s.index('= [',i); b=s.index('\n]\n',a)
body=re.sub(r'//.*','',s[a+3:b]); n=len([x for x in body.split(',') if x.strip()]); assert n%8==0
s=re.sub(r'ART_SCRIPTS: \[u8; \d+\]',f'ART_SCRIPTS: [u8; {n}]',s); print('bytes',n)
open('../source/art.blood','w',newline='\n',encoding='utf-8').write(s)
