"""
Convert colaid_project_overview.md to a beautifully styled HTML with
inline SVG diagrams for system architecture, color sensing pipeline,
and daltonization flowchart.
"""
import markdown
import re
import os

# --- Paths ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MD_SOURCE  = os.path.join(
    os.path.expanduser("~"),
    ".gemini", "antigravity", "brain",
    "5ce49704-5bcf-424b-a98a-a50216ae6062",
    "colaid_project_overview.md",
)
HTML_OUT   = os.path.join(SCRIPT_DIR, "colaid_project_overview.html")

# --- Read Markdown ---
with open(MD_SOURCE, "r", encoding="utf-8") as f:
    md_text = f.read()

# --- Remove mermaid code blocks (we replace with SVGs) ---
md_text = re.sub(r'```mermaid\s*\n.*?\n```', '', md_text, flags=re.DOTALL)

# --- Convert to HTML ---
html_body = markdown.markdown(
    md_text,
    extensions=["tables", "fenced_code", "codehilite", "toc", "attr_list", "md_in_html"],
    extension_configs={"codehilite": {"css_class": "highlight", "guess_lang": False}},
)

# ==================== SVG DIAGRAMS ====================

SYSTEM_ARCH_SVG = '''
<div class="diagram-container">
  <div class="diagram-title">Figure 1 — COLAID System Architecture</div>
  <svg viewBox="0 0 1000 520" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" style="max-width:100%;height:auto;">
    <defs>
      <filter id="shadow" x="-4%" y="-4%" width="108%" height="112%">
        <feDropShadow dx="1" dy="2" stdDeviation="3" flood-opacity="0.1"/>
      </filter>
      <marker id="arrowBlue" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#3b82f6"/></marker>
      <marker id="arrowGray" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#94a3b8"/></marker>
      <marker id="arrowBoth" viewBox="0 0 10 7" refX="0" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M10,0 L0,3.5 L10,7Z" fill="#3b82f6"/></marker>
    </defs>

    <!-- TIER 1: SMART EYEWEAR -->
    <rect x="20" y="30" width="280" height="380" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2" filter="url(#shadow)"/>
    <rect x="20" y="30" width="280" height="44" rx="14" fill="#1e40af"/>
    <rect x="20" y="58" width="280" height="16" fill="#1e40af"/>
    <text x="160" y="58" text-anchor="middle" fill="white" font-size="15" font-weight="700">TIER 1 — Smart Eyewear</text>

    <!-- ESP32 -->
    <rect x="55" y="95" width="210" height="44" rx="8" fill="#dbeafe" stroke="#60a5fa" stroke-width="1.5"/>
    <text x="160" y="122" text-anchor="middle" fill="#1e3a5f" font-size="13" font-weight="600">ESP32 Microcontroller</text>

    <!-- Color Sensor -->
    <rect x="55" y="155" width="210" height="44" rx="8" fill="#dbeafe" stroke="#60a5fa" stroke-width="1.5"/>
    <text x="160" y="175" text-anchor="middle" fill="#1e3a5f" font-size="11.5" font-weight="500">TCS3200 / TCS34725</text>
    <text x="160" y="190" text-anchor="middle" fill="#64748b" font-size="10">Color Sensor</text>

    <!-- Buzzer -->
    <rect x="55" y="215" width="210" height="40" rx="8" fill="#dbeafe" stroke="#60a5fa" stroke-width="1.5"/>
    <text x="160" y="240" text-anchor="middle" fill="#1e3a5f" font-size="12" font-weight="500">Piezo Buzzer (PWM)</text>

    <!-- Status LED -->
    <rect x="55" y="270" width="210" height="40" rx="8" fill="#dbeafe" stroke="#60a5fa" stroke-width="1.5"/>
    <text x="160" y="295" text-anchor="middle" fill="#1e3a5f" font-size="12" font-weight="500">Status LED (GPIO 2)</text>

    <!-- TWS -->
    <rect x="55" y="330" width="210" height="44" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="5,3"/>
    <text x="160" y="350" text-anchor="middle" fill="#92400e" font-size="11.5" font-weight="500">TWS Earphones</text>
    <text x="160" y="365" text-anchor="middle" fill="#b45309" font-size="10">(via A2DP Audio)</text>

    <!-- Arrow: Sensor → ESP -->
    <line x1="160" y1="155" x2="160" y2="139" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arrowBlue)"/>
    <!-- Arrow: ESP → Buzzer -->
    <line x1="160" y1="139" x2="160" y2="215" stroke="#3b82f6" stroke-width="1.5" marker-end="url(#arrowBlue)"/>

    <!-- TIER 2: FLUTTER APP -->
    <rect x="370" y="30" width="260" height="380" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2" filter="url(#shadow)"/>
    <rect x="370" y="30" width="260" height="44" rx="14" fill="#15803d"/>
    <rect x="370" y="58" width="260" height="16" fill="#15803d"/>
    <text x="500" y="58" text-anchor="middle" fill="white" font-size="15" font-weight="700">TIER 2 — Flutter App</text>

    <rect x="395" y="95" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="118" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">Camera Module</text>

    <rect x="395" y="143" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="166" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">Ishihara Test (17 plates)</text>

    <rect x="395" y="191" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="214" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">BLE Manager (Singleton)</text>

    <rect x="395" y="239" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="262" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">Daltonize UI + Filters</text>

    <rect x="395" y="287" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="310" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">Text-to-Speech Engine</text>

    <rect x="395" y="335" width="210" height="36" rx="8" fill="#dcfce7" stroke="#4ade80" stroke-width="1.5"/>
    <text x="500" y="358" text-anchor="middle" fill="#14532d" font-size="12" font-weight="500">Settings / ThemeProvider</text>

    <!-- TIER 3: FLASK BACKEND -->
    <rect x="700" y="30" width="280" height="380" rx="14" fill="#faf5ff" stroke="#a855f7" stroke-width="2" filter="url(#shadow)"/>
    <rect x="700" y="30" width="280" height="44" rx="14" fill="#7e22ce"/>
    <rect x="700" y="58" width="280" height="16" fill="#7e22ce"/>
    <text x="840" y="58" text-anchor="middle" fill="white" font-size="15" font-weight="700">TIER 3 — Flask Backend</text>

    <rect x="730" y="95" width="220" height="44" rx="8" fill="#f3e8ff" stroke="#c084fc" stroke-width="1.5"/>
    <text x="840" y="122" text-anchor="middle" fill="#3b0764" font-size="13" font-weight="500">REST API Server</text>

    <rect x="730" y="155" width="220" height="52" rx="8" fill="#f3e8ff" stroke="#c084fc" stroke-width="1.5"/>
    <text x="840" y="177" text-anchor="middle" fill="#3b0764" font-size="12" font-weight="500">Daltonize Engine</text>
    <text x="840" y="195" text-anchor="middle" fill="#7e22ce" font-size="10">(Brettel / Viénot Model)</text>

    <rect x="730" y="223" width="220" height="44" rx="8" fill="#f3e8ff" stroke="#c084fc" stroke-width="1.5"/>
    <text x="840" y="244" text-anchor="middle" fill="#3b0764" font-size="12" font-weight="500">User Auth (PBKDF2)</text>
    <text x="840" y="259" text-anchor="middle" fill="#7e22ce" font-size="10">Flask-Login + Werkzeug</text>

    <rect x="730" y="283" width="220" height="44" rx="8" fill="#f3e8ff" stroke="#c084fc" stroke-width="1.5"/>
    <text x="840" y="310" text-anchor="middle" fill="#3b0764" font-size="13" font-weight="500">MongoDB Atlas</text>

    <!-- CONNECTION ARROWS -->
    <!-- BLE UART: Tier1 ↔ Tier2 -->
    <line x1="300" y1="210" x2="370" y2="210" stroke="#3b82f6" stroke-width="2.5" marker-end="url(#arrowBlue)" marker-start="url(#arrowBoth)"/>
    <rect x="306" y="192" width="58" height="36" rx="6" fill="white" stroke="#3b82f6" stroke-width="1"/>
    <text x="335" y="206" text-anchor="middle" fill="#1e40af" font-size="8.5" font-weight="600">BLE</text>
    <text x="335" y="218" text-anchor="middle" fill="#1e40af" font-size="8.5" font-weight="600">UART</text>

    <!-- HTTP REST: Tier2 ↔ Tier3 -->
    <line x1="630" y1="210" x2="700" y2="210" stroke="#a855f7" stroke-width="2.5" marker-end="url(#arrowBlue)" marker-start="url(#arrowBoth)"/>
    <rect x="636" y="192" width="58" height="36" rx="6" fill="white" stroke="#a855f7" stroke-width="1"/>
    <text x="665" y="206" text-anchor="middle" fill="#7e22ce" font-size="8.5" font-weight="600">HTTP</text>
    <text x="665" y="218" text-anchor="middle" fill="#7e22ce" font-size="8.5" font-weight="600">REST</text>

    <!-- TTS → TWS dashed arrow -->
    <path d="M395,305 Q330,400 265,365" stroke="#94a3b8" stroke-width="1.5" fill="none" stroke-dasharray="6,3" marker-end="url(#arrowGray)"/>
    <text x="310" y="395" text-anchor="middle" fill="#64748b" font-size="9" font-style="italic">Audio Route</text>

    <!-- Legend -->
    <rect x="20" y="440" width="960" height="60" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
    <circle cx="50" cy="470" r="8" fill="#1e40af"/><text x="65" y="474" fill="#334155" font-size="10">Hardware (ESP32 + Sensors)</text>
    <circle cx="280" cy="470" r="8" fill="#15803d"/><text x="295" y="474" fill="#334155" font-size="10">Mobile App (Flutter/Dart)</text>
    <circle cx="490" cy="470" r="8" fill="#7e22ce"/><text x="505" y="474" fill="#334155" font-size="10">Cloud Backend (Python/Flask)</text>
    <rect x="680" y="462" width="16" height="16" rx="4" fill="#fef3c7" stroke="#f59e0b" stroke-width="1" stroke-dasharray="3,2"/>
    <text x="703" y="474" fill="#334155" font-size="10">Optional Component</text>
  </svg>
</div>
'''

COLOR_PIPELINE_SVG = '''
<div class="diagram-container">
  <div class="diagram-title">Figure 2 — Color Sensing &amp; CVD Detection Pipeline (ESP32 Firmware)</div>
  <svg viewBox="0 0 1000 440" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" style="max-width:100%;height:auto;">
    <defs>
      <filter id="sh2" x="-3%" y="-3%" width="106%" height="110%">
        <feDropShadow dx="1" dy="1" stdDeviation="2" flood-opacity="0.08"/>
      </filter>
      <marker id="a2" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#475569"/></marker>
      <marker id="aRed" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#ef4444"/></marker>
      <marker id="aGreen" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#22c55e"/></marker>
    </defs>

    <!-- ROW 1: SENSOR PROCESSING -->
    <!-- Box 1: Raw Read -->
    <rect x="15" y="40" width="140" height="68" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="85" y="65" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Raw Sensor</text>
    <text x="85" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Read</text>
    <text x="85" y="98" text-anchor="middle" fill="#64748b" font-size="8.5">TCS3200 / TCS34725</text>

    <line x1="155" y1="74" x2="180" y2="74" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Box 2: Multi-Sample -->
    <rect x="185" y="40" width="140" height="68" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="255" y="65" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Multi-Sample</text>
    <text x="255" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Averaging</text>
    <text x="255" y="98" text-anchor="middle" fill="#64748b" font-size="8.5">5 samples × 15ms</text>

    <line x1="325" y1="74" x2="350" y2="74" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Box 3: Calibration -->
    <rect x="355" y="40" width="140" height="68" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="425" y="65" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Calibration</text>
    <text x="425" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Multipliers</text>
    <text x="425" y="98" text-anchor="middle" fill="#64748b" font-size="8.5">calR · calG · calB</text>

    <line x1="495" y1="74" x2="520" y2="74" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Box 4: Gamma -->
    <rect x="525" y="40" width="130" height="68" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="590" y="65" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Gamma</text>
    <text x="590" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Correction</text>
    <text x="590" y="98" text-anchor="middle" fill="#64748b" font-size="8.5">γ = 0.6 (TCS3200)</text>

    <line x1="655" y1="74" x2="680" y2="74" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Box 5: RGB→HSV -->
    <rect x="685" y="40" width="140" height="68" rx="10" fill="#fef9c3" stroke="#eab308" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="755" y="65" text-anchor="middle" fill="#713f12" font-size="11" font-weight="600">RGB → HSV</text>
    <text x="755" y="80" text-anchor="middle" fill="#713f12" font-size="11" font-weight="600">Conversion</text>
    <text x="755" y="98" text-anchor="middle" fill="#a16207" font-size="8.5">H:0-360° S:0-100 V:0-100</text>

    <!-- ROW 2: BRANCH - Two paths from HSV -->
    <!-- Arrow down-left: HSV → Color Name -->
    <line x1="720" y1="108" x2="720" y2="133" stroke="#475569" stroke-width="1.5"/>
    <line x1="720" y1="133" x2="330" y2="133" stroke="#475569" stroke-width="1.5"/>
    <line x1="330" y1="133" x2="330" y2="160" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Arrow down-right: HSV → CVD Check -->
    <line x1="790" y1="108" x2="790" y2="133" stroke="#475569" stroke-width="1.5"/>
    <line x1="790" y1="133" x2="700" y2="133" stroke="#475569" stroke-width="1.5"/>
    <line x1="700" y1="133" x2="700" y2="160" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>

    <!-- Box 6: Color Name -->
    <rect x="220" y="165" width="220" height="60" rx="10" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="330" y="190" text-anchor="middle" fill="#14532d" font-size="12" font-weight="600">Color Name Classification</text>
    <text x="330" y="210" text-anchor="middle" fill="#16a34a" font-size="9.5">30+ names (Red, Teal, Navy, Olive...)</text>

    <!-- Box 7: CVD Confusion Detection + Stability -->
    <rect x="580" y="165" width="240" height="60" rx="10" fill="#ffedd5" stroke="#f97316" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="700" y="190" text-anchor="middle" fill="#7c2d12" font-size="12" font-weight="600">CVD Confusion Detection</text>
    <text x="700" y="210" text-anchor="middle" fill="#c2410c" font-size="9.5">Protan / Deutan / Tritan</text>

    <!-- Stability Filter feeds into CVD -->
    <rect x="860" y="155" width="120" height="50" rx="8" fill="#e0f2fe" stroke="#0ea5e9" stroke-width="1.5" stroke-dasharray="5,3"/>
    <text x="920" y="177" text-anchor="middle" fill="#0c4a6e" font-size="10" font-weight="500">Stability</text>
    <text x="920" y="192" text-anchor="middle" fill="#0c4a6e" font-size="10" font-weight="500">Filter (3/5)</text>
    <line x1="860" y1="195" x2="820" y2="195" stroke="#0ea5e9" stroke-width="1.5" marker-end="url(#a2)" stroke-dasharray="5,3"/>

    <!-- DIAMOND: Confused? -->
    <line x1="700" y1="225" x2="700" y2="260" stroke="#475569" stroke-width="1.5" marker-end="url(#a2)"/>
    <polygon points="700,265 745,295 700,325 655,295" fill="#fef3c7" stroke="#eab308" stroke-width="1.5"/>
    <text x="700" y="298" text-anchor="middle" fill="#713f12" font-size="12" font-weight="700">Confused?</text>

    <!-- YES path (left → red) -->
    <line x1="655" y1="295" x2="510" y2="295" stroke="#ef4444" stroke-width="2" marker-end="url(#aRed)"/>
    <text x="590" y="288" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="700">YES</text>

    <rect x="280" y="275" width="225" height="48" rx="10" fill="#fee2e2" stroke="#ef4444" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="392" y="295" text-anchor="middle" fill="#7f1d1d" font-size="11" font-weight="600">Severity Alert (1–3 beeps)</text>
    <text x="392" y="312" text-anchor="middle" fill="#991b1b" font-size="9.5">2kHz / 3kHz / 4kHz buzzer tones</text>

    <!-- Arrow down to BLE notify confused -->
    <line x1="392" y1="323" x2="392" y2="355" stroke="#ef4444" stroke-width="1.5" marker-end="url(#aRed)"/>
    <rect x="280" y="360" width="225" height="40" rx="10" fill="#fee2e2" stroke="#ef4444" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="392" y="378" text-anchor="middle" fill="#7f1d1d" font-size="10" font-weight="600">BLE → "CONFUSED:ColorName"</text>
    <text x="392" y="393" text-anchor="middle" fill="#991b1b" font-size="9">TTS: "Warning. Red. May be hard to distinguish."</text>

    <!-- NO path (right → green) -->
    <line x1="745" y1="295" x2="850" y2="295" stroke="#22c55e" stroke-width="2" marker-end="url(#aGreen)"/>
    <text x="790" y="288" text-anchor="middle" fill="#16a34a" font-size="10" font-weight="700">NO</text>

    <rect x="855" y="275" width="130" height="44" rx="10" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="920" y="295" text-anchor="middle" fill="#14532d" font-size="11" font-weight="600">Confirm</text>
    <text x="920" y="310" text-anchor="middle" fill="#16a34a" font-size="9.5">Optional chirp</text>

    <line x1="920" y1="319" x2="920" y2="355" stroke="#22c55e" stroke-width="1.5" marker-end="url(#aGreen)"/>
    <rect x="830" y="360" width="180" height="40" rx="10" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5" filter="url(#sh2)"/>
    <text x="920" y="378" text-anchor="middle" fill="#14532d" font-size="10" font-weight="600">BLE → "VISIBLE:ColorName"</text>
    <text x="920" y="393" text-anchor="middle" fill="#16a34a" font-size="9">TTS: "Green"</text>
  </svg>
</div>
'''

DALTONIZE_SVG = '''
<div class="diagram-container">
  <div class="diagram-title">Figure 3 — Daltonization Algorithm Pipeline (Flask Backend)</div>
  <svg viewBox="0 0 1000 200" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" style="max-width:100%;height:auto;">
    <defs>
      <filter id="sh3" x="-3%" y="-3%" width="106%" height="110%"><feDropShadow dx="1" dy="1" stdDeviation="2" flood-opacity="0.08"/></filter>
      <marker id="a3" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#7e22ce"/></marker>
    </defs>

    <!-- Step 1 -->
    <rect x="5" y="55" width="105" height="70" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="57" y="82" text-anchor="middle" fill="#1e3a5f" font-size="10" font-weight="600">Input</text>
    <text x="57" y="97" text-anchor="middle" fill="#1e3a5f" font-size="10" font-weight="600">sRGB Image</text>
    <text x="57" y="115" text-anchor="middle" fill="#64748b" font-size="8">📷</text>

    <line x1="110" y1="90" x2="125" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 2 -->
    <rect x="130" y="55" width="115" height="70" rx="10" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="187" y="80" text-anchor="middle" fill="#3b0764" font-size="10" font-weight="600">Inverse Gamma</text>
    <text x="187" y="95" text-anchor="middle" fill="#3b0764" font-size="10" font-weight="600">Correction</text>
    <text x="187" y="113" text-anchor="middle" fill="#7e22ce" font-size="8.5">Linearize (γ=2.4)</text>

    <line x1="245" y1="90" x2="260" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 3 -->
    <rect x="265" y="55" width="115" height="70" rx="10" fill="#ffedd5" stroke="#f97316" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="322" y="78" text-anchor="middle" fill="#7c2d12" font-size="10" font-weight="600">CVD Simulation</text>
    <text x="322" y="93" text-anchor="middle" fill="#7c2d12" font-size="10" font-weight="600">Matrix (3×3)</text>
    <text x="322" y="113" text-anchor="middle" fill="#c2410c" font-size="8">P / D / T</text>

    <line x1="380" y1="90" x2="395" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 4 -->
    <rect x="400" y="55" width="115" height="70" rx="10" fill="#fef9c3" stroke="#eab308" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="457" y="80" text-anchor="middle" fill="#713f12" font-size="10" font-weight="600">Calculate Error</text>
    <text x="457" y="97" text-anchor="middle" fill="#a16207" font-size="9">Original − Simulated</text>

    <line x1="515" y1="90" x2="530" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 5 -->
    <rect x="535" y="55" width="115" height="70" rx="10" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="592" y="78" text-anchor="middle" fill="#14532d" font-size="10" font-weight="600">Redistribute</text>
    <text x="592" y="93" text-anchor="middle" fill="#14532d" font-size="10" font-weight="600">Error</text>
    <text x="592" y="113" text-anchor="middle" fill="#16a34a" font-size="8">→ visible channels</text>

    <line x1="650" y1="90" x2="665" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 6 -->
    <rect x="670" y="55" width="115" height="70" rx="10" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="727" y="80" text-anchor="middle" fill="#14532d" font-size="10" font-weight="600">Add Correction</text>
    <text x="727" y="97" text-anchor="middle" fill="#16a34a" font-size="9">Original + Error</text>

    <line x1="785" y1="90" x2="800" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 7 -->
    <rect x="805" y="55" width="90" height="70" rx="10" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="850" y="80" text-anchor="middle" fill="#3b0764" font-size="10" font-weight="600">Forward</text>
    <text x="850" y="95" text-anchor="middle" fill="#3b0764" font-size="10" font-weight="600">Gamma</text>
    <text x="850" y="113" text-anchor="middle" fill="#7e22ce" font-size="8.5">Back to sRGB</text>

    <line x1="895" y1="90" x2="910" y2="90" stroke="#7e22ce" stroke-width="1.5" marker-end="url(#a3)"/>

    <!-- Step 8 -->
    <rect x="915" y="55" width="75" height="70" rx="10" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5" filter="url(#sh3)"/>
    <text x="952" y="82" text-anchor="middle" fill="#1e3a5f" font-size="10" font-weight="600">Output</text>
    <text x="952" y="97" text-anchor="middle" fill="#1e3a5f" font-size="10" font-weight="600">Image</text>
    <text x="952" y="115" text-anchor="middle" fill="#64748b" font-size="8">✅</text>

    <!-- Title bar -->
    <rect x="250" y="145" width="500" height="35" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
    <text x="500" y="168" text-anchor="middle" fill="#64748b" font-size="10">Each step operates on every pixel. Images resized to max 800px. Output as PNG bytes.</text>
  </svg>
</div>
'''

BLE_SEQUENCE_SVG = '''
<div class="diagram-container">
  <div class="diagram-title">Figure 4 — BLE Communication Sequence (Phone ↔ Eyewear)</div>
  <svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" style="max-width:100%;height:auto;">
    <defs>
      <marker id="seqArr" viewBox="0 0 10 7" refX="10" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M0,0 L10,3.5 L0,7Z" fill="#475569"/></marker>
      <marker id="seqArrR" viewBox="0 0 10 7" refX="0" refY="3.5" markerWidth="8" markerHeight="6" orient="auto"><path d="M10,0 L0,3.5 L10,7Z" fill="#475569"/></marker>
    </defs>

    <!-- Lifelines -->
    <rect x="60" y="10" width="130" height="36" rx="8" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5"/>
    <text x="125" y="33" text-anchor="middle" fill="#14532d" font-size="12" font-weight="600">Flutter App</text>
    <line x1="125" y1="46" x2="125" y2="400" stroke="#22c55e" stroke-width="1.5" stroke-dasharray="6,4"/>

    <rect x="335" y="10" width="130" height="36" rx="8" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="400" y="33" text-anchor="middle" fill="#1e3a5f" font-size="12" font-weight="600">ESP32 Eyewear</text>
    <line x1="400" y1="46" x2="400" y2="400" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="6,4"/>

    <rect x="610" y="10" width="130" height="36" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="675" y="33" text-anchor="middle" fill="#92400e" font-size="12" font-weight="600">TWS Earphones</text>
    <line x1="675" y1="46" x2="675" y2="400" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="6,4"/>

    <!-- 1. Connect -->
    <line x1="125" y1="75" x2="400" y2="75" stroke="#475569" stroke-width="1.5" marker-end="url(#seqArr)"/>
    <text x="262" y="68" text-anchor="middle" fill="#1e40af" font-size="10" font-weight="500">connect() + createBond()</text>

    <!-- 2. Discover Services -->
    <line x1="125" y1="105" x2="400" y2="105" stroke="#475569" stroke-width="1.5" marker-end="url(#seqArr)"/>
    <text x="262" y="98" text-anchor="middle" fill="#1e40af" font-size="10" font-weight="500">discoverServices() → subscribe TX</text>

    <!-- 3. Send CVD Profile -->
    <line x1="125" y1="145" x2="400" y2="145" stroke="#475569" stroke-width="1.5" marker-end="url(#seqArr)"/>
    <rect x="155" y="130" width="210" height="20" rx="4" fill="#eff6ff"/>
    <text x="262" y="144" text-anchor="middle" fill="#1e40af" font-size="10" font-weight="500">sendCVDProfile("protanopia")</text>

    <!-- 4. Ack beep -->
    <line x1="400" y1="175" x2="125" y2="175" stroke="#475569" stroke-width="1.5" marker-end="url(#seqArrR)" stroke-dasharray="5,3"/>
    <text x="262" y="168" text-anchor="middle" fill="#64748b" font-size="9.5" font-style="italic">ackBeep() 🔊</text>

    <!-- 5. Confused color detected -->
    <rect x="5" y="200" width="790" height="85" rx="6" fill="#fff1f2" stroke="#fecaca" stroke-width="1"/>
    <text x="22" y="215" fill="#991b1b" font-size="9" font-weight="600">COLOR CONFUSED DETECTED</text>

    <line x1="400" y1="230" x2="125" y2="230" stroke="#ef4444" stroke-width="1.5" marker-end="url(#seqArrR)"/>
    <text x="262" y="223" text-anchor="middle" fill="#dc2626" font-size="10" font-weight="600">"CONFUSED:Vivid Red"</text>

    <line x1="125" y1="260" x2="675" y2="260" stroke="#f59e0b" stroke-width="1.5" marker-end="url(#seqArr)"/>
    <text x="400" y="253" text-anchor="middle" fill="#b45309" font-size="10" font-weight="500">TTS → "Warning. Vivid Red. May be hard to distinguish."</text>

    <!-- 6. Visible color detected -->
    <rect x="5" y="300" width="790" height="85" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1"/>
    <text x="22" y="315" fill="#15803d" font-size="9" font-weight="600">COLOR VISIBLE DETECTED</text>

    <line x1="400" y1="335" x2="125" y2="335" stroke="#22c55e" stroke-width="1.5" marker-end="url(#seqArrR)"/>
    <text x="262" y="328" text-anchor="middle" fill="#16a34a" font-size="10" font-weight="600">"VISIBLE:Forest Green"</text>

    <line x1="125" y1="365" x2="675" y2="365" stroke="#f59e0b" stroke-width="1.5" marker-end="url(#seqArr)"/>
    <text x="400" y="358" text-anchor="middle" fill="#b45309" font-size="10" font-weight="500">TTS → "Forest Green"</text>
  </svg>
</div>
'''

# === Inject SVGs into HTML at appropriate locations ===

# Insert system arch after "These three tiers communicate through two protocols"
html_body = html_body.replace(
    '<h2>3.',
    SYSTEM_ARCH_SVG + '\n<h2>3.',
    1
)

# Insert color pipeline after "3.2 How Color Sensing Works" section  
html_body = html_body.replace(
    '<h3>3.3 Classifying Colors by Name',
    COLOR_PIPELINE_SVG + '\n<h3>3.3 Classifying Colors by Name',
    1
)

# Insert daltonize SVG before "The process works in six stages"
html_body = html_body.replace(
    '<h3>5.2 The Daltonization Engine',
    '<h3>5.2 The Daltonization Engine\n' + DALTONIZE_SVG,
    1
)

# Insert BLE sequence after "3.7 Bluetooth Low Energy Communication" content
html_body = html_body.replace(
    '<h3>3.8 A2DP',
    BLE_SEQUENCE_SVG + '\n<h3>3.8 A2DP',
    1
)

# --- Full HTML doc ---
html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>COLAID — Project Overview</title>
<style>
  @page {{ size: A4; margin: 20mm 18mm; }}
  @media print {{
    body {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    h2 {{ page-break-before: always; }}
    h2:first-of-type {{ page-break-before: avoid; }}
    pre, table, blockquote, .diagram-container {{ page-break-inside: avoid; }}
  }}
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    font-family: 'Inter', -apple-system, sans-serif;
    font-size: 11pt; line-height: 1.7; color: #1e293b;
    background: #fff; max-width: 210mm; margin: 0 auto; padding: 24px 32px;
  }}
  h1 {{ font-size: 28pt; font-weight: 800; color: #0f172a; margin-bottom: 4px; letter-spacing: -0.5px; border-bottom: 3px solid #3b82f6; padding-bottom: 12px; }}
  h2 {{ font-size: 18pt; font-weight: 700; color: #1e40af; margin-top: 36px; margin-bottom: 14px; padding-bottom: 6px; border-bottom: 2px solid #dbeafe; }}
  h3 {{ font-size: 14pt; font-weight: 600; color: #1e3a5f; margin-top: 24px; margin-bottom: 10px; }}
  h4 {{ font-size: 11pt; font-weight: 600; color: #334155; margin-top: 18px; margin-bottom: 8px; }}
  p {{ margin-bottom: 12px; text-align: justify; hyphens: auto; }}
  h1 + h3 {{ font-size: 12pt; font-weight: 400; font-style: italic; color: #64748b; margin-top: -2px; margin-bottom: 20px; border: none; }}
  hr {{ border: none; border-top: 1.5px solid #e2e8f0; margin: 28px 0; }}
  strong {{ font-weight: 600; color: #0f172a; }}
  em {{ font-style: italic; color: #475569; }}
  a {{ color: #2563eb; text-decoration: none; }}
  ul, ol {{ margin-bottom: 12px; padding-left: 24px; }}
  li {{ margin-bottom: 4px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 10pt; }}
  thead th {{ background: #1e40af; color: #fff; font-weight: 600; padding: 10px 12px; text-align: left; font-size: 9.5pt; text-transform: uppercase; letter-spacing: 0.5px; }}
  tbody td {{ padding: 8px 12px; border-bottom: 1px solid #e2e8f0; vertical-align: top; }}
  tbody tr:nth-child(even) {{ background: #f8fafc; }}
  code {{ font-family: 'JetBrains Mono', monospace; font-size: 9.5pt; background: #f1f5f9; color: #be185d; padding: 2px 5px; border-radius: 4px; }}
  pre {{ background: #0f172a; color: #e2e8f0; padding: 16px 20px; border-radius: 8px; overflow-x: auto; margin: 16px 0; font-size: 9pt; line-height: 1.5; }}
  pre code {{ background: transparent; color: inherit; padding: 0; }}
  blockquote {{ border-left: 4px solid #3b82f6; background: #eff6ff; padding: 12px 16px; margin: 16px 0; border-radius: 0 6px 6px 0; font-size: 10.5pt; color: #1e3a5f; }}
  blockquote p {{ margin-bottom: 4px; }}
  .diagram-container {{
    margin: 24px 0; padding: 16px;
    background: #ffffff; border: 1.5px solid #e2e8f0; border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  }}
  .diagram-title {{
    text-align: center; font-size: 11pt; font-weight: 600; color: #334155;
    margin-bottom: 12px; letter-spacing: 0.3px;
  }}
  .footer {{
    margin-top: 40px; padding-top: 16px; border-top: 1px solid #e2e8f0;
    text-align: center; font-size: 9pt; color: #94a3b8;
  }}
</style>
</head>
<body>
{html_body}
<div class="footer">
  COLAID — Color Aid for the Visually Different &nbsp;|&nbsp; Project Exhibition Documentation &nbsp;|&nbsp; 2026
</div>
</body>
</html>"""

with open(HTML_OUT, "w", encoding="utf-8") as f:
    f.write(html_doc)

print(f"✅ HTML with diagrams generated: {HTML_OUT}")
print(f"   → System Architecture diagram (Figure 1)")
print(f"   → Color Sensing Pipeline flowchart (Figure 2)")
print(f"   → Daltonization Algorithm flowchart (Figure 3)")
print(f"   → BLE Communication Sequence diagram (Figure 4)")
print()
print("Open in Chrome/Edge → Ctrl+P → Save as PDF (enable 'Background graphics')")
