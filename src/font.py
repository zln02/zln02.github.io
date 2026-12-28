"""index.html 에 새로 들어간 글자를 글꼴 파일에 더한다.

준비: pip install fonttools brotli, npm pack pretendard 로 받은 PretendardVariable.woff2
실행: python3 src/font.py <PretendardVariable.woff2 위치>
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "fonts" / "pretendard.woff2"


def codes(path):
    return set(TTFont(path).getBestCmap())


def main(source):
    old = codes(OUT)
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    text = re.sub(r"<(script|style)\b.*?</\1>", "", html, flags=re.S)
    need = old | {ord(c) for c in text if ord(c) > 31}
    with tempfile.TemporaryDirectory() as tmp:
        listing = Path(tmp) / "unicodes.txt"
        listing.write_text(",".join(f"{c:X}" for c in sorted(need)), encoding="utf-8")
        subprocess.run([sys.executable, "-m", "fontTools.subset", source, f"--unicodes-file={listing}",
                        "--layout-features=*", "--flavor=woff2", f"--output-file={OUT}"], check=True)
    new = codes(OUT)
    print(f"글자 {len(old)} → {len(new)}개, 빠진 글자 {len(old - new)}개")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
