#!/usr/bin/env python3
"""Append the publisher's clearly labelled Instagram creator promotion to the Hindi Bible homepage."""
from pathlib import Path
import sys

MARKER = "avnish-creator-promo"
PROMO = """
<section class="avnish-creator-promo" aria-labelledby="avnish-creator-promo-title">
  <style>
    .avnish-creator-promo{box-sizing:border-box;width:min(1180px,calc(100% - 32px));margin:clamp(32px,6vw,72px) auto;padding:clamp(20px,4vw,36px);border:1px solid #dbe4ee;border-radius:22px;background:#f5f8fc;color:#172b43;font-family:inherit}
    .avnish-creator-promo *{box-sizing:border-box}
    .avnish-creator-promo__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(260px,390px);gap:clamp(22px,4vw,42px);align-items:center}
    .avnish-creator-promo__eyebrow{margin:0 0 10px;color:#315b82;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}
    .avnish-creator-promo h2{margin:0 0 12px;color:#172b43;font-size:clamp(24px,3vw,34px);line-height:1.2}
    .avnish-creator-promo__copy{max-width:560px;margin:0 0 20px;color:#43566b;font-size:15px;line-height:1.65}
    .avnish-creator-promo__follow{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 20px;border-radius:999px;background:#183e67;color:#fff!important;text-decoration:none!important;font-size:14px;font-weight:800}

    .avnish-creator-promo__actions{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 8px}
    .avnish-creator-promo__watch-cta{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 20px;border-radius:999px;background:#e8c477;color:#172333!important;text-decoration:none!important;font-size:14px;font-weight:850;box-shadow:0 4px 14px rgba(0,0,0,.12)}
    .avnish-creator-promo__watch-cta:hover{background:#f5d995}
    .avnish-creator-promo__note{margin:14px 0 0;color:#596d82;font-size:11px;line-height:1.5}
    .avnish-creator-promo__media{width:100%;max-width:390px;margin:auto}
    .avnish-creator-promo__frame{display:block;width:100%;height:500px;border:0;border-radius:16px;background:#0b1018}
    .avnish-creator-promo__watch{display:inline-block;margin:10px 0 0;color:#214f7c!important;font-size:13px;font-weight:700;text-decoration:underline}
    @media(max-width:760px){.avnish-creator-promo{width:calc(100% - 24px);margin:32px auto;padding:20px}.avnish-creator-promo__grid{grid-template-columns:1fr}.avnish-creator-promo__media{max-width:390px}.avnish-creator-promo__frame{height:480px}}
  </style>
  <div class="avnish-creator-promo__grid">
    <div>
      <p class="avnish-creator-promo__eyebrow">प्रचारित सामग्री · Creator update</p>
      <h2 id="avnish-creator-promo-title">2026 की झलकियाँ Instagram पर देखें</h2>
      <p class="avnish-creator-promo__copy">साल के खास पलों की Reel देखें और creator updates के लिए Follow करें।</p>
      <div class="avnish-creator-promo__actions">
        <a class="avnish-creator-promo__watch-cta" href="https://www.instagram.com/reel/DhmvKLkseB9/" target="_blank" rel="noopener noreferrer" aria-label="Instagram पर Avnish Ahirwar की 2026 recap Reel देखें">2026 की Reel देखें ↗</a>
        <a class="avnish-creator-promo__follow" href="https://www.instagram.com/avnish_ahirwar/" target="_blank" rel="noopener noreferrer" aria-label="Instagram पर Avnish Ahirwar को Follow करें">Follow @avnish_ahirwar ↗</a>
      </div>
      <p class="avnish-creator-promo__note">यह वेबसाइट प्रकाशक का promotional link है। वीडियो Instagram पर host होता है और उसकी availability Instagram की privacy settings पर निर्भर करती है।</p>
    </div>
    <div class="avnish-creator-promo__media">
      <iframe class="avnish-creator-promo__frame" title="Avnish Ahirwar का Instagram Reel" src="https://www.instagram.com/reel/DhmvKLkseB9/embed" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowfullscreen></iframe>
      <a class="avnish-creator-promo__watch" href="https://www.instagram.com/reel/DhmvKLkseB9/" target="_blank" rel="noopener noreferrer">Instagram पर Reel देखें ↗</a>
    </div>
  </div>
</section>
"""

def main() -> None:
    dist = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dist")
    index = dist / "index.html"
    if not index.is_file():
        raise SystemExit(f"Homepage not found: {index}")
    html = index.read_text(encoding="utf-8")
    if MARKER in html:
        print("Instagram creator promotion already present; no duplicate added.")
        return
    anchor = "</main>"
    position = html.lower().rfind(anchor)
    if position < 0:
        anchor = "</body>"
        position = html.lower().rfind(anchor)
    if position < 0:
        raise SystemExit("Could not find a safe homepage insertion point.")
    html = html[:position] + PROMO + "\n" + html[position:]
    index.write_text(html, encoding="utf-8")
    if MARKER not in index.read_text(encoding="utf-8"):
        raise SystemExit("Post-build verification failed.")
    print(f"Added Instagram creator promotion to {index}")

if __name__ == "__main__":
    main()
