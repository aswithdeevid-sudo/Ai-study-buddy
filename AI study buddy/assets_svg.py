"""
assets_svg.py - Custom SVG illustrations and icons matching the AI Study Buddy design.
"""


def _compact(html: str) -> str:
    """Remove leading indentation and blank lines so Markdown never treats HTML/SVG as a code block."""
    return "\n".join(line.strip() for line in html.splitlines() if line.strip())


GRAD_CAP_LOGO_SVG = _compact("""
<svg width="64" height="52" viewBox="0 0 64 52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M32 6L4 19L32 32L60 19L32 6Z" fill="#7CD8AF" stroke="#A6EAC9" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M15 24.5V37.5C15 37.5 22.5 43.5 32 43.5C41.5 43.5 49 37.5 49 37.5V24.5L32 32L15 24.5Z" fill="#5BC296"/>
  <path d="M51 23V37" stroke="#F6C84C" stroke-width="2.6" stroke-linecap="round"/>
  <circle cx="51" cy="39" r="3" fill="#F6C84C"/>
  <path d="M48.5 41.5L51 47L53.5 41.5H48.5Z" fill="#EA9E1F"/>
</svg>
""")

TROPHY_SVG = _compact("""
<svg width="56" height="52" viewBox="0 0 56 52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M16 11H40V23C40 29.6274 34.6274 35 28 35C21.3726 35 16 29.6274 16 23V11Z" fill="url(#trophyGrad)"/>
  <path d="M16 14H10.5C9.11929 14 8 15.1193 8 16.5V19.5C8 23.0899 10.9101 26 14.5 26H16" stroke="#F6C84C" stroke-width="3" stroke-linecap="round"/>
  <path d="M40 14H45.5C46.8807 14 48 15.1193 48 16.5V19.5C48 23.0899 45.0899 26 41.5 26H40" stroke="#F6C84C" stroke-width="3" stroke-linecap="round"/>
  <rect x="25" y="34" width="6" height="7" fill="#EA9F1F"/>
  <rect x="19" y="41" width="18" height="5" rx="2.5" fill="#F7C948"/>
  <path d="M10 8L11.2 10.8L14 12L11.2 13.2L10 16L8.8 13.2L6 12L8.8 10.8L10 8Z" fill="#FFE082"/>
  <path d="M47 6L48 8.2L50.2 9.2L48 10.2L47 12.4L46 10.2L43.8 9.2L46 8.2L47 6Z" fill="#FFE082"/>
  <circle cx="46" cy="31" r="1.7" fill="#FFE082"/>
  <defs>
    <linearGradient id="trophyGrad" x1="16" y1="11" x2="40" y2="35" gradientUnits="userSpaceOnUse">
      <stop stop-color="#FFE066"/>
      <stop offset="1" stop-color="#EA9A15"/>
    </linearGradient>
  </defs>
</svg>
""")

PYTHON_BADGE_SVG = _compact("""
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M11.9 2C8.7 2 8.9 3.4 8.9 3.4V5.9H12V6.7H7.1C7.1 6.7 4.5 6.4 4.5 10.2C4.5 14 6.8 13.8 6.8 13.8H8.3V11.8C8.3 11.8 8.2 9.5 10.5 9.5H14.2C14.2 9.5 16.3 9.5 16.3 7.4V4.2C16.3 4.2 16.6 2 11.9 2ZM9.9 3.3C10.3 3.3 10.6 3.6 10.6 4C10.6 4.4 10.3 4.7 9.9 4.7C9.5 4.7 9.2 4.4 9.2 4C9.2 3.6 9.5 3.3 9.9 3.3Z" fill="#3776AB"/>
  <path d="M12.1 22C15.3 22 15.1 20.6 15.1 20.6V18.1H12V17.3H16.9C16.9 17.3 19.5 17.6 19.5 13.8C19.5 10 17.2 10.2 17.2 10.2H15.7V12.2C15.7 12.2 15.8 14.5 13.5 14.5H9.8C9.8 14.5 7.7 14.5 7.7 16.6V19.8C7.7 19.8 7.4 22 12.1 22ZM14.1 20.7C13.7 20.7 13.4 20.4 13.4 20C13.4 19.6 13.7 19.3 14.1 19.3C14.5 19.3 14.8 19.6 14.8 20C14.8 20.4 14.5 20.7 14.1 20.7Z" fill="#FFD43B"/>
</svg>
""")

LIGHTBULB_SVG = _compact("""
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M12 3C8.68629 3 6 5.68629 6 9C6 11.2208 7.2066 13.1599 9 14.1973V16.5C9 17.0523 9.44772 17.5 10 17.5H14C14.5523 17.5 15 17.0523 15 16.5V14.1973C16.7934 13.1599 18 11.2208 18 9C18 5.68629 15.3137 3 12 3Z" fill="#FFD447" stroke="#2D3732" stroke-width="1.5"/>
  <path d="M10 20.5H14" stroke="#2D3732" stroke-width="1.7" stroke-linecap="round"/>
  <path d="M12 1V2" stroke="#E5A910" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M4.5 4.5L5.5 5.5" stroke="#E5A910" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M19.5 4.5L18.5 5.5" stroke="#E5A910" stroke-width="1.5" stroke-linecap="round"/>
</svg>
""")

BOOKMARK_SVG = _compact("""
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M6 4C6 2.89543 6.89543 2 8 2H16C17.1046 2 18 2.89543 18 4V21L12 17L6 21V4Z" fill="#0F4636"/>
</svg>
""")

GAMEPAD_SVG = _compact("""
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M6.5 6H17.5C20.2 6 22 8.2 21.8 11L21.3 15.5C21 17.5 19.3 18.5 17.8 17.5L15.4 15.8C14.8 15.4 14.1 15.2 13.4 15.2H10.6C9.9 15.2 9.2 15.4 8.6 15.8L6.2 17.5C4.7 18.5 3 17.5 2.7 15.5L2.2 11C2 8.2 3.8 6 6.5 6Z" fill="#4C249E"/>
  <path d="M7.5 9V12M6 10.5H9" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round"/>
  <circle cx="15.5" cy="9.5" r="0.9" fill="#FFFFFF"/>
  <circle cx="17.5" cy="11.2" r="0.9" fill="#FFFFFF"/>
</svg>
""")

CLIPBOARD_SVG = _compact("""
<svg width="92" height="92" viewBox="0 0 110 110" fill="none" xmlns="http://www.w3.org/2000/svg">
  <g transform="rotate(-8 55 55)">
    <rect x="24" y="18" width="64" height="80" rx="10" fill="#FFFFFF" stroke="#4D299B" stroke-width="3"/>
    <rect x="42" y="10" width="28" height="14" rx="5" fill="#7D56D1" stroke="#4D299B" stroke-width="2.5"/>
    <circle cx="40" cy="40" r="6" fill="#D5F3E3"/>
    <path d="M37 40L39.2 42.2L43.5 37.8" stroke="#1E8E5A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="52" y="37" width="24" height="5.5" rx="2.75" fill="#C9BCEF"/>
    <circle cx="40" cy="58" r="6" fill="#D5F3E3"/>
    <path d="M37 58L39.2 60.2L43.5 55.8" stroke="#1E8E5A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="52" y="55" width="24" height="5.5" rx="2.75" fill="#C9BCEF"/>
    <circle cx="40" cy="76" r="6" fill="#D5F3E3"/>
    <path d="M37 76L39.2 78.2L43.5 73.8" stroke="#1E8E5A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="52" y="73" width="20" height="5.5" rx="2.75" fill="#C9BCEF"/>
  </g>
</svg>
""")

CHART_SVG = _compact("""
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="3" y="13" width="4.2" height="8" rx="1.5" fill="#0F4636"/>
  <rect x="9.9" y="8" width="4.2" height="13" rx="1.5" fill="#0F4636"/>
  <rect x="16.8" y="4" width="4.2" height="17" rx="1.5" fill="#0F4636"/>
</svg>
""")

BUBBLE_ICON_SVG = _compact("""
<svg width="32" height="32" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M18 5C10.268 5 4 10.149 4 16.5C4 19.65 5.54 22.5 8.04 24.58L6.6 30.2L12.56 27.36C14.27 27.78 16.1 28 18 28C25.732 28 32 22.851 32 16.5C32 10.149 25.732 5 18 5Z" fill="#468AF2"/>
  <circle cx="12.5" cy="16.5" r="1.8" fill="#FFFFFF"/>
  <circle cx="18" cy="16.5" r="1.8" fill="#FFFFFF"/>
  <circle cx="23.5" cy="16.5" r="1.8" fill="#FFFFFF"/>
</svg>
""")

TARGET_ICON_SVG = _compact("""
<svg width="32" height="32" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="18" cy="18" r="13" fill="#E65249"/>
  <circle cx="18" cy="18" r="8.5" fill="#FFFFFF"/>
  <circle cx="18" cy="18" r="4.2" fill="#E65249"/>
  <path d="M27.5 8.5L18.5 17.5" stroke="#2D3732" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M25.5 6.5L28 8.5L30 11" stroke="#3B82F6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
""")

STAR_ICON_SVG = _compact("""
<svg width="32" height="32" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M18 4L21.9 12.1L30.8 13.3L24.3 19.5L25.9 28.4L18 24.1L10.1 28.4L11.7 19.5L5.2 13.3L14.1 12.1L18 4Z" fill="#F8B929" stroke="#EA9A15" stroke-width="1.4" stroke-linejoin="round"/>
</svg>
""")

MIC_HEADER_SVG = _compact("""
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="9" y="3" width="6" height="11" rx="3" fill="#182C25"/>
  <path d="M5.5 11.5C5.5 15.0899 8.41015 18 12 18C15.5899 18 18.5 15.0899 18.5 11.5" stroke="#182C25" stroke-width="2" stroke-linecap="round"/>
  <path d="M12 18V21M9 21H15" stroke="#182C25" stroke-width="2" stroke-linecap="round"/>
</svg>
""")

WAVEFORM_LEFT_SVG = _compact("""
<svg width="56" height="38" viewBox="0 0 56 38" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="15" width="3.5" height="8" rx="1.75" fill="#F4BC86"/>
  <rect x="9" y="11" width="3.5" height="16" rx="1.75" fill="#F3AE72"/>
  <rect x="16" y="6" width="3.5" height="26" rx="1.75" fill="#F09C56"/>
  <rect x="23" y="10" width="3.5" height="18" rx="1.75" fill="#EE8D3E"/>
  <rect x="30" y="3" width="3.5" height="32" rx="1.75" fill="#EC7F2D"/>
  <rect x="37" y="9" width="3.5" height="20" rx="1.75" fill="#EB7220"/>
  <rect x="44" y="13" width="3.5" height="12" rx="1.75" fill="#F19F5B"/>
  <rect x="51" y="16" width="3.5" height="6" rx="1.75" fill="#F4BC86"/>
</svg>
""")

WAVEFORM_RIGHT_SVG = _compact("""
<svg width="56" height="38" viewBox="0 0 56 38" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1.5" y="16" width="3.5" height="6" rx="1.75" fill="#F4BC86"/>
  <rect x="8.5" y="13" width="3.5" height="12" rx="1.75" fill="#F19F5B"/>
  <rect x="15.5" y="9" width="3.5" height="20" rx="1.75" fill="#EB7220"/>
  <rect x="22.5" y="3" width="3.5" height="32" rx="1.75" fill="#EC7F2D"/>
  <rect x="29.5" y="10" width="3.5" height="18" rx="1.75" fill="#EE8D3E"/>
  <rect x="36.5" y="6" width="3.5" height="26" rx="1.75" fill="#F09C56"/>
  <rect x="43.5" y="11" width="3.5" height="16" rx="1.75" fill="#F3AE72"/>
  <rect x="50.5" y="15" width="3.5" height="8" rx="1.75" fill="#F4BC86"/>
</svg>
""")

HERO_ILLUSTRATION_HTML = _compact("""
<div class="hero-wrap">
  <svg class="hero-bg-waves" viewBox="0 0 1000 220" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M0,120 C140,60 280,150 440,95 C610,35 760,130 1000,70 L1000,220 L0,220 Z" fill="#E3F4EA" opacity="0.75"/>
    <path d="M0,155 C190,115 320,185 520,135 C710,90 850,165 1000,120 L1000,220 L0,220 Z" fill="#CEEBD9" opacity="0.85"/>
    <path d="M0,188 C220,162 410,202 640,170 C810,148 910,185 1000,168 L1000,220 L0,220 Z" fill="#BBE2CB" opacity="0.9"/>
  </svg>
  <div class="hero-inner">
    <div class="hero-copy">
      <div class="hero-title">
        Ask. Learn. <span class="grow-word">Grow.<svg class="grow-swoosh" viewBox="0 0 140 16" fill="none"><path d="M4 11C42 3 98 3 136 10" stroke="#F4C542" stroke-width="4.5" stroke-linecap="round"/></svg></span>
      </div>
      <div class="hero-sub">
        Get simple explanations, save your study<br>and take quizzes anytime!
      </div>
      <div class="hero-books">
        <svg width="84" height="38" viewBox="0 0 84 38" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect x="2" y="25" width="66" height="10" rx="3" fill="#17614C"/>
          <rect x="6" y="27" width="54" height="6" rx="2" fill="#E7F6EE"/>
          <rect x="10" y="14" width="60" height="10" rx="3" fill="#2A9D6B"/>
          <rect x="14" y="16" width="48" height="6" rx="2" fill="#F5FBF8"/>
          <rect x="6" y="4" width="56" height="9" rx="3" fill="#0F4636"/>
          <rect x="10" y="6" width="44" height="5" rx="2" fill="#CBECD9"/>
        </svg>
      </div>
    </div>
    <div class="hero-mascot">
      <svg width="215" height="200" viewBox="0 0 220 205" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M36 48L39 55L46 58L39 61L36 68L33 61L26 58L33 55L36 48Z" fill="#FFD147"/>
        <path d="M52 24L59 32" stroke="#FFD147" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M40 34L48 39" stroke="#FFD147" stroke-width="3" stroke-linecap="round"/>
        <path d="M188 74L190 80L196 82L190 84L188 90L186 84L180 82L186 80L188 74Z" fill="#FFD147"/>
        <circle cx="177" cy="52" r="3" fill="#7AD3A5"/>
        <circle cx="29" cy="95" r="2.8" fill="#7AD3A5"/>
        <path d="M112 10L64 29L112 48L160 29L112 10Z" fill="#1B324B"/>
        <path d="M84 36V49C84 49 97 56 112 56C127 56 140 49 140 49V36L112 48L84 36Z" fill="#264363"/>
        <path d="M150 33V56" stroke="#F6C84C" stroke-width="3" stroke-linecap="round"/>
        <circle cx="150" cy="58" r="3.5" fill="#F6C84C"/>
        <rect x="67" y="45" width="90" height="68" rx="26" fill="#FFFFFF" stroke="#1E354D" stroke-width="4.5"/>
        <rect x="57" y="67" width="11" height="24" rx="5.5" fill="#2D62B5" stroke="#1E354D" stroke-width="3"/>
        <rect x="156" y="67" width="11" height="24" rx="5.5" fill="#2D62B5" stroke="#1E354D" stroke-width="3"/>
        <rect x="78" y="56" width="68" height="46" rx="16" fill="#11273D"/>
        <path d="M92 78C94 72 101 72 103 78" stroke="#45E2F5" stroke-width="4" stroke-linecap="round"/>
        <path d="M121 78C123 72 130 72 132 78" stroke="#45E2F5" stroke-width="4" stroke-linecap="round"/>
        <path d="M105 88C108 93 116 93 119 88" stroke="#45E2F5" stroke-width="3.5" stroke-linecap="round"/>
        <rect x="77" y="114" width="70" height="58" rx="22" fill="#FFFFFF" stroke="#1E354D" stroke-width="4.5"/>
        <rect x="93" y="122" width="38" height="22" rx="9" fill="#DCECF9"/>
        <path d="M77 128C59 124 53 108 51 95" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round"/>
        <path d="M77 128C59 124 53 108 51 95" stroke="#1E354D" stroke-width="4.2" stroke-linecap="round"/>
        <circle cx="51" cy="94" r="9" fill="#FFFFFF" stroke="#1E354D" stroke-width="3.5"/>
        <path d="M51 86V73" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>
        <path d="M51 86V73" stroke="#1E354D" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M147 128C160 132 162 146 154 156" stroke="#FFFFFF" stroke-width="13" stroke-linecap="round"/>
        <path d="M147 128C160 132 162 146 154 156" stroke="#1E354D" stroke-width="4.2" stroke-linecap="round"/>
        <path d="M73 149L112 158L112 191L73 181V149Z" fill="#2A9D6B" stroke="#175C41" stroke-width="3" stroke-linejoin="round"/>
        <path d="M151 149L112 158L112 191L151 181V149Z" fill="#35B27B" stroke="#175C41" stroke-width="3" stroke-linejoin="round"/>
        <path d="M78 145L112 153V185L78 176V145Z" fill="#F8FDF9" stroke="#175C41" stroke-width="2.2" stroke-linejoin="round"/>
        <path d="M146 145L112 153V185L146 176V145Z" fill="#FFFFFF" stroke="#175C41" stroke-width="2.2" stroke-linejoin="round"/>
        <path d="M85 156L104 160M85 164L104 168M120 160L139 156M120 168L139 164" stroke="#85C7A7" stroke-width="2.2" stroke-linecap="round"/>
      </svg>
    </div>
    <div class="hero-tagline">
      <div class="tagline-top">Your AI</div>
      <div class="tagline-bot">Study Buddy!</div>
    </div>
  </div>
</div>
""")
