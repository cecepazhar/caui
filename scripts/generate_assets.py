import html
import os
import subprocess
from pathlib import Path
from PIL import Image

APPS = [
    {
        "id": "caterm",
        "name": "CATerm",
        "color": "#EF4444",
        "glyph": """> <line x1="120" y1="290" x2="200" y2="290" stroke="#EF4444" stroke-width="24" stroke-linecap="round"/>""",
        "svg_content": """
          <path d="M120 200 L180 256 L120 312" fill="none" stroke="#EF4444" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
          <line x1="210" y1="312" x2="280" y2="312" stroke="#EDEDED" stroke-width="26" stroke-linecap="round"/>
        """
    },
    {
        "id": "camark",
        "name": "CAMark",
        "color": "#06B6D4",
        "svg_content": """
          <path d="M120 310 V200 L170 260 L220 200 V310" fill="none" stroke="#06B6D4" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M280 220 V310 M250 280 L280 310 L310 280" fill="none" stroke="#EDEDED" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
        """
    },
    {
        "id": "castudio",
        "name": "CAStudio",
        "color": "#8B5CF6",
        "svg_content": """
          <path d="M200 180 L280 256 L200 332 L120 256 Z" fill="none" stroke="#8B5CF6" stroke-width="24" stroke-linejoin="round"/>
          <circle cx="200" cy="256" r="28" fill="#EDEDED"/>
        """
    },
    {
        "id": "caforge",
        "name": "CAForge",
        "color": "#d8b26a",
        "tagline": "Game & App Asset Forge",
        "style": "dock",
        "svg_content": """
          <g fill="none" stroke="#d8b26a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="23" cy="23" r="2.5"/>
            <path d="M 23.00 14.00 L 23.00 8.00"/>
            <path d="M 30.79 27.50 L 35.99 30.50"/>
            <path d="M 15.21 27.50 L 10.01 30.50"/>
          </g>
        """
    },
    {
        "id": "cacash",
        "name": "CACash",
        "color": "#10B981",
        "svg_content": """
          <path d="M260 200 C240 180 160 180 140 220 C120 260 120 280 140 300 C160 330 240 330 260 310" fill="none" stroke="#10B981" stroke-width="24" stroke-linecap="round"/>
          <line x1="110" y1="256" x2="270" y2="256" stroke="#EDEDED" stroke-width="20" stroke-linecap="round"/>
        """
    },
    {
        "id": "catama",
        "name": "CATama",
        "color": "#F59E0B",
        "svg_content": """
          <rect x="130" y="190" width="140" height="130" rx="16" fill="none" stroke="#F59E0B" stroke-width="24"/>
          <rect x="160" y="230" width="20" height="20" rx="4" fill="#EDEDED"/>
          <rect x="220" y="230" width="20" height="20" rx="4" fill="#EDEDED"/>
          <path d="M170 280 Q200 300 230 280" fill="none" stroke="#F59E0B" stroke-width="16" stroke-linecap="round"/>
          <line x1="140" y1="170" x2="160" y2="190" stroke="#F59E0B" stroke-width="18" stroke-linecap="round"/>
          <line x1="260" y1="170" x2="240" y2="190" stroke="#F59E0B" stroke-width="18" stroke-linecap="round"/>
        """
    },
    {
        "id": "fathstore",
        "name": "FathStore",
        "color": "#3B82F6",
        "svg_content": """
          <path d="M120 220 L150 170 H250 L280 220 V320 H120 Z" fill="none" stroke="#3B82F6" stroke-width="24" stroke-linejoin="round"/>
          <line x1="120" y1="220" x2="280" y2="220" stroke="#3B82F6" stroke-width="20"/>
          <path d="M170 250 A30 30 0 0 0 230 250" fill="none" stroke="#EDEDED" stroke-width="18" stroke-linecap="round"/>
        """
    },
    {
        "id": "cabench",
        "name": "CABench",
        "color": "#EC4899",
        "svg_content": """
          <path d="M210 170 L140 270 H200 L190 340 L260 240 H200 Z" fill="none" stroke="#EC4899" stroke-width="24" stroke-linejoin="round" stroke-linecap="round"/>
        """
    },
    {
        "id": "catable",
        "name": "CATable",
        "color": "#6366F1",
        "svg_content": """
          <rect x="120" y="180" width="160" height="150" rx="14" fill="none" stroke="#6366F1" stroke-width="22"/>
          <line x1="120" y1="230" x2="280" y2="230" stroke="#6366F1" stroke-width="18"/>
          <line x1="120" y1="280" x2="280" y2="280" stroke="#6366F1" stroke-width="18"/>
          <line x1="200" y1="180" x2="200" y2="330" stroke="#6366F1" stroke-width="18"/>
        """
    },
    {
        "id": "capost",
        "name": "CAPost",
        "color": "#F97316",
        "svg_content": """
          <circle cx="200" cy="256" r="65" fill="none" stroke="#F97316" stroke-width="22"/>
          <path d="M165 256 L200 220 L235 256 M200 225 V295" fill="none" stroke="#EDEDED" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        """
    },
    {
        "id": "cabook",
        "name": "CABook",
        "color": "#14B8A6",
        "svg_content": """
          <path d="M200 210 Q150 180 120 190 V310 Q150 300 200 320 Q250 300 280 190 V310 Q250 300 200 320" fill="none" stroke="#14B8A6" stroke-width="22" stroke-linejoin="round"/>
          <line x1="200" y1="210" x2="200" y2="320" stroke="#EDEDED" stroke-width="20"/>
        """
    },
    {
        "id": "caproduct",
        "name": "CAProduct",
        "color": "#84CC16",
        "svg_content": """
          <polyline points="120,310 170,260 210,285 270,195" fill="none" stroke="#84CC16" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
          <polyline points="230,195 270,195 270,235" fill="none" stroke="#84CC16" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
        """
    },
    {
        "id": "cavision",
        "name": "CAVision",
        "color": "#0EA5E9",
        "svg_content": """
          <path d="M120 256 Q200 170 280 256 Q200 342 120 256 Z" fill="none" stroke="#0EA5E9" stroke-width="24" stroke-linejoin="round"/>
          <circle cx="200" cy="256" r="30" fill="none" stroke="#EDEDED" stroke-width="20"/>
          <circle cx="200" cy="256" r="10" fill="#0EA5E9"/>
        """
    },
    {
        "id": "caentech",
        "name": "CAEntech",
        "color": "#D97706",
        "svg_content": """
          <circle cx="200" cy="256" r="65" fill="none" stroke="#D97706" stroke-width="22"/>
          <path d="M200 195 V256 L240 275" fill="none" stroke="#EDEDED" stroke-width="20" stroke-linecap="round"/>
        """
    },
    {
        "id": "caigent",
        "name": "CAIgent",
        "color": "#A855F7",
        "svg_content": """
          <circle cx="200" cy="190" r="25" fill="none" stroke="#A855F7" stroke-width="20"/>
          <circle cx="140" cy="300" r="22" fill="none" stroke="#EDEDED" stroke-width="18"/>
          <circle cx="260" cy="300" r="22" fill="none" stroke="#EDEDED" stroke-width="18"/>
          <line x1="185" y1="210" x2="155" y2="280" stroke="#A855F7" stroke-width="18"/>
          <line x1="215" y1="210" x2="245" y2="280" stroke="#A855F7" stroke-width="18"/>
        """
    },
    {
        "id": "gcchub",
        "name": "GCC Hub",
        "color": "#FFFFFF",
        "svg_content": """
          <polygon points="200,165 275,210 275,300 200,345 125,300 125,210" fill="none" stroke="#FFFFFF" stroke-width="24" stroke-linejoin="round"/>
          <circle cx="200" cy="255" r="25" fill="#FFFFFF"/>
        """
    },
    {
        "id": "caframework",
        "name": "CAFramework",
        "color": "#64748B",
        "svg_content": """
          <polygon points="200,170 270,210 200,250 130,210" fill="none" stroke="#64748B" stroke-width="20" stroke-linejoin="round"/>
          <polygon points="200,240 270,280 200,320 130,280" fill="none" stroke="#EDEDED" stroke-width="20" stroke-linejoin="round"/>
        """
    },
    {
        "id": "caui",
        "name": "CAUI",
        "color": "#E2E8F0",
        "svg_content": """
          <!-- Emblem Mini (single object: two halves + centre block) -->
          <path fill-rule="evenodd" clip-rule="evenodd" d="M175 190 L120 220 V255 L175 285 V245 L160 238 L175 230 V190 Z" fill="#E2E8F0" />
          <path fill-rule="evenodd" clip-rule="evenodd" d="M225 190 L280 220 V255 L225 285 V245 L240 238 L225 230 V190 Z" fill="#E2E8F0" />
          <rect x="185" y="230" width="30" height="30" rx="6" fill="none" stroke="#E2E8F0" stroke-width="12"/>
        """
    }
]

def build_dock_svgs(app: dict) -> tuple[str, str, str, str]:
    """Minimal dock style: 46px tile, 1px border, one monoline gold glyph.

    Used by CAForge (`style: "dock"`). No crest watermark, no glow, no
    gradient, no secondary colour — this matches the CA family dock strip.
    """
    glyph = app["svg_content"]
    color = app["color"]
    icon = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" width="100%" height="100%">
  <rect x="0.5" y="0.5" width="45" height="45" rx="12" fill="#111214" stroke="#303236" stroke-width="1"/>
  <g>
    {glyph}
  </g>
</svg>"""
    transparent = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" width="100%" height="100%">
  <g>
    {glyph}
  </g>
</svg>"""
    light = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" width="100%" height="100%">
  <rect x="0.5" y="0.5" width="45" height="45" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
  <g>
    {glyph}
  </g>
</svg>"""
    wordmark = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 160" width="512" height="160">
  <rect x="0.5" y="0.5" width="511" height="159" rx="24" fill="#111214" stroke="#303236" stroke-width="1"/>
  <g transform="translate(20 57)">
    <rect x="0.5" y="0.5" width="45" height="45" rx="12" fill="#111214" stroke="#303236" stroke-width="1"/>
    {glyph}
  </g>
  <text x="90" y="82" text-anchor="start" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="38" font-weight="700" fill="#FFFFFF">{html.escape(app['name'])}</text>
  <text x="90" y="110" text-anchor="start" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="500" fill="{color}">{html.escape(app['tagline'])}</text>
</svg>"""
    return icon, transparent, light, wordmark


# Override with CAUI_ASSETS_DIR to generate into a checkout at a different path.
BASE_DIR = Path(os.environ.get("CAUI_ASSETS_DIR", "/home/cecepazhar/Product/caui/src/lib/assets"))
BASE_DIR.mkdir(parents=True, exist_ok=True)

SIZES = [32, 64, 128, 256, 512]

# Optional comma-separated id filter (e.g. CAUI_ASSET_IDS=caforge) so a single
# family can be regenerated without touching the other 17 icon folders.
_only = os.environ.get("CAUI_ASSET_IDS", "").strip()
SELECTED = {part.strip() for part in _only.split(",") if part.strip()}
APPS_TO_GENERATE = [app for app in APPS if not SELECTED or app["id"] in SELECTED]

for app in APPS_TO_GENERATE:
    app_dir = BASE_DIR / app["id"]
    app_dir.mkdir(parents=True, exist_ok=True)
    color = app["color"]

    # 1. icon.svg (Standard Dark Theme HUD Squircle)
    icon_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <radialGradient id="glow_{app['id']}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#121217" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="border_grad_{app['id']}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#272732" stop-opacity="0.8"/>
    </linearGradient>
  </defs>

  <!-- Squircle Container 16px radius relative to 400px is 64px -->
  <rect x="16" y="16" width="368" height="368" rx="68" fill="#121217" stroke="url(#border_grad_{app['id']})" stroke-width="6"/>
  <rect x="20" y="20" width="360" height="360" rx="64" fill="url(#glow_{app['id']})"/>

  <!-- App Specific Glyph — satu objek, tanpa watermark/crest -->
  <g>
    {app['svg_content']}
  </g>
</svg>"""

    # 2. icon-transparent.svg (No background/border for taskbars)
    icon_transparent_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <g>
    {app['svg_content']}
  </g>
</svg>"""

    # 3. icon-light.svg (Light mode background)
    icon_light_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <linearGradient id="border_light_{app['id']}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#E2E8F0" stop-opacity="0.8"/>
    </linearGradient>
  </defs>
  <rect x="16" y="16" width="368" height="368" rx="68" fill="#FFFFFF" stroke="url(#border_light_{app['id']})" stroke-width="6"/>
  <g>
    {app['svg_content']}
  </g>
</svg>"""

    # 4. icon-icon-text.svg (wordmark lockup, same template as caui/camark/cabench).
    icon_text_svg = ""
    if app.get("tagline"):
        icon_text_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="symbolGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F1D9A6" />
      <stop offset="100%" stop-color="{color}" />
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.25" />
      <stop offset="100%" stop-color="{color}" stop-opacity="0" />
    </radialGradient>
  </defs>

  <!-- Background squircle -->
  <rect x="24" y="24" width="464" height="464" rx="112" fill="#0A0A0C" stroke="{color}" stroke-width="4" stroke-opacity="0.35"/>

  <g transform="translate(256, 185) scale(0.72) translate(-256, -256)">
    <circle cx="256" cy="256" r="200" fill="url(#glow)"/>
    <g fill="none">
      {app['svg_content']}
    </g>
  </g>

  <text x="256" y="390" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif" font-size="38" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">{html.escape(app['name'])}</text>
  <text x="256" y="425" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif" font-size="16" font-weight="500" fill="#94A3B8" letter-spacing="0.2">{html.escape(app['tagline'])}</text>
</svg>"""

    if app.get("style") == "dock":
        icon_svg, icon_transparent_svg, icon_light_svg, icon_text_svg = build_dock_svgs(app)

    (app_dir / "icon.svg").write_text(icon_svg)
    (app_dir / "icon-transparent.svg").write_text(icon_transparent_svg)
    (app_dir / "icon-light.svg").write_text(icon_light_svg)
    if icon_text_svg:
        (app_dir / "icon-icon-text.svg").write_text(icon_text_svg)

    # Convert to PNGs using ImageMagick
    for size in SIZES:
        png_path = app_dir / f"icon-{size}.png"
        subprocess.run([
            "magick",
            "-background", "none",
            "-density", str(size * 2),
            str(app_dir / "icon.svg"),
            "-resize", f"{size}x{size}",
            str(png_path)
        ], check=True)

    # Convert to .ico (multi-resolution 16, 32, 48, 64, 128, 256)
    ico_path = app_dir / "icon.ico"
    subprocess.run([
        "magick",
        "-background", "none",
        str(app_dir / "icon-256.png"),
        "-define", "icon:auto-resize=256,128,64,48,32,16",
        str(ico_path)
    ], check=True)

    # Canonical 512px PNG used by consumers that expect plain `icon.png`.
    (app_dir / "icon.png").write_bytes((app_dir / "icon-512.png").read_bytes())

    print(f"Generated assets for {app['name']} ({app['id']})")

print(f"All {len(APPS_TO_GENERATE)} CA application icon & theme asset set(s) generated successfully.")
