import io

text = "Welcome to my space......."
FS = 44
CW = FS * 0.6
N = len(text)
W = 16 + int(N * CW) + 26
H = 84
ADV = CW * 0.995

times = []
widths = []
for i in range(N + 1):
    times.append(round(i / N, 4))
    widths.append(round(16 + i * ADV, 2))

kt = ";".join(str(t) for t in times)
vals = ";".join(str(w) for w in widths)
end = widths[-1]
base = int(H * 0.66)

lines = []
lines.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H))
lines.append('  <defs>')
lines.append('    <clipPath id="type">')
lines.append('      <rect x="0" y="0" width="0" height="%d">' % H)
lines.append('        <animate attributeName="width" values="%s" keyTimes="%s" calcMode="discrete" dur="2.2s" fill="freeze"/>' % (vals, kt))
lines.append('      </rect>')
lines.append('    </clipPath>')
lines.append('  </defs>')
lines.append('  <text x="16" y="%d" textLength="%.1f" lengthAdjust="spacing" '
             'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
             'font-size="%d" fill="#00eeee" clip-path="url(#type)">%s</text>' % (base, N * ADV, FS, text))
lines.append('  <rect x="%.1f" y="%d" width="%d" height="%d" fill="#00eeee" opacity="0">' % (
    end + 3, base - int(FS * 0.78), int(FS * 0.5), int(FS * 0.92)))
lines.append('    <animate attributeName="opacity" values="0;0;1;0;1;0;1;0" keyTimes="0;0.86;0.88;0.91;0.93;0.96;0.98;1" dur="3.2s" repeatCount="indefinite"/>')
lines.append('  </rect>')
lines.append('</svg>')

with io.open("typewriter.svg", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines) + "\n")
print("ok", W, H, end)
