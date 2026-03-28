# NetSentinel - AI-Powered Network Anomaly Detection System

A professional cybersecurity dashboard UI built with Tailwind CSS that replicates the NetSentinel admin console for real-time network traffic analysis and anomaly detection.

## Overview

This is a complete implementation of the NetSentinel dashboard featuring "Technical Elegance" - a fusion of brutalist data density and high-end editorial layouts. The design system emphasizes absolute clarity, intentional asymmetry, and glassmorphic UI elements for a command center aesthetic.

## Files Included

- **dashboard.html** - Main HTML with Tailwind CSS configuration and complete interface
- **script.js** - Interactive functionality for anomaly detection and reporting
- **styles.css** - Archived (no longer used - styling via Tailwind)
- **README.md** - This file
- **stitch/** - Design system specifications and reference files

## Design System Features

✨ **Design Philosophy:**
- **Creative North Star**: The Sovereign Observer - a digital command center
- **"No-Line" Rule**: Zero 1px solid borders; boundaries via background shifts, tonal transitions, and negative space
- **Glass & Gradient**: Glassmorphism effects with 40% opacity and 12px blur
- **Dual Typography**: Space Grotesk for command voice, Inter for intelligence voice
- **Deep Void Palette**: Navy/black base (#0b1326) with cyan signals (#8ed5ff)

🎨 **Color Palette:**
- **Primary**: #8ed5ff (signal blue)
- **Secondary**: #4ae176 (active green)
- **Surface**: #0b1326 (deep void)
- **Error**: #ffb4ab (warning red)
- **Surfaces**: tiered hierarchy for depth without borders

## Core Features

✨ **Functionality:**
- Real-time anomaly detection with confidence metrics
- Network traffic parameter analysis (Duration, Protocol, Service, Bytes)
- Live system activity log with timestamps
- Dynamic threat level indicator (Secure/Caution/Critical)
- Report generation and download
- Active topology visualization
- 24/7 UTC time display

🛠️ **Interactive Components:**
- **Detect Anomaly Button**: Triggers analysis with 1.5s simulation
- **Threat Level Indicator**: Visual bar with three-tier assessment
- **Result Card**: Dynamic status updates (Normal/Suspicious/Anomaly)
- **System Log**: Auto-scrolling activity feed
- **Menu Navigation**: Sidebar with active state management

## How to Use

1. **Open Dashboard**
   - Open `dashboard.html` in any modern browser (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)
   - No server or dependencies required

2. **Analyze Traffic**
   - Input network parameters in the Traffic Parameter Input section:
     - Duration (ms): Network connection duration
     - Protocol Type: TCP, UDP, or ICMP
     - Service: HTTP, FTP, SMTP, or Other
     - Source Bytes: Data sent from source
     - Destination Bytes: Data received at destination
   - Click **"DETECT ANOMALY"** button

3. **View Results**
   - Real-time Result section shows:
     - Status badge (Normal Traffic / Suspicious / Anomaly Detected)
     - Confidence percentage (85-100%)
     - Detection Latency (2-8ms)
     - Threat Level Indicator (visual bar + badge)

4. **Generate Report**
   - Click **"Generate Report"** in the sidebar
   - Text file downloads with analysis summary

5. **Monitor Activity**
   - Watch System Activity Log for real-time entries
   - Navigate menu items to trigger log entries

## Technical Stack

**Frontend:**
- HTML5 semantic markup
- Tailwind CSS 3+ (via CDN)
- Vanilla JavaScript (no frameworks)
- Material Symbols Icons

**Fonts:**
- Space Grotesk (headlines & commands)
- Inter (body & labels)
- JetBrains Mono (code/data)

**Color Variables:**
- 30+ custom Tailwind color tokens
- CSS variables for consistent theming
- 40% opacity glassmorphism with backdrop-filter blur(12px)

**Browser Support:**
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Design Specifications

### Surface Hierarchy (No Borders Rule)
```
Base:              surface (#0b1326)
Secondary Zones:   surface-container-low (#131b2e)
Focus Areas:       surface-container (#171f33)
High Priority:     surface-container-highest (#2d3449)
Bright/Contrast:   surface-bright (#31394d)
```

### Typography Hierarchy
- **Display-lg/md**: Critical metrics (Space Grotesk, bold)
- **Headline-sm**: Section titles (Space Grotesk, semi-bold)
- **Body**: Dense information (Inter, regular)
- **Label-sm**: Metadata tags (Inter, uppercase)
- **Mono**: System data (JetBrains Mono)

### Component Patterns
- **Buttons**: Gradient primary (#8ed5ff → #38bdf8) with glow on hover
- **Cards**: Glass panels with 15% ghost border when needed
- **Inputs**: Focus ring (#primary/20) with surface-bright background shift
- **Threat Indicator**: Three-tier bar (33%/66%/100%) with color coding

## Customization

### Change Primary Colors
Edit the Tailwind config in `dashboard.html`:
```javascript
colors: {
    "primary": "#8ed5ff",           // Main signal color
    "primary-container": "#38bdf8", // Accent
    "secondary": "#4ae176",         // Active/success
    "error": "#ffb4ab",             // Warnings
    // ... more colors
}
```

### Modify Input Parameters
Edit the form fields in the "Traffic Parameter Input" section of `dashboard.html`

### Implement Real Backend
Modify `detectAnomaly()` in `script.js` to call your API instead of simulating results:
```javascript
const response = await fetch('/api/analyze', {
    method: 'POST',
    body: JSON.stringify({ duration, protocol, service, ... })
});
```

## Advanced Features (Future)

- WebSocket integration for live data streaming
- Chart.js for traffic visualization
- Historical data persistence
- User authentication system
- CSV/PDF export formats
- Dark/Light theme toggle
- Customizable dashboard widgets
- Multi-user collaboration
- Real anomaly detection ML models

## File Structure

```
DMA PROJECT/
├── dashboard.html          # Main app (Tailwind + HTML)
├── script.js              # Interactive functionality
├── styles.css             # Archived (Tailwind used instead)
├── README.md              # Documentation
├── stitch/                # Design system files
│   ├── DESIGN.md         # Complete design specifications
│   ├── code.html         # Reference implementation
│   └── screen.png        # Design mockup
├── archive/              # NSL-KDD dataset files
└── model.pkl, scaler.pkl # ML model artifacts
```

## Design Philosophy Quotes

> "This design system moves beyond the 'utilitarian dashboard' to create an environment of absolute clarity and high-stakes authority. We are not just displaying data; we are curating a digital command center."

> "By utilizing intentional asymmetry, overlapping translucent layers, and high-contrast typographic scales, we break the 'template' look typical of SaaS platforms."

> "Technical Elegance — a fusion of brutalist data density and high-end editorial layouts."

## License

This dashboard UI is provided for educational and commercial development purposes.

---

**NetSentinel v4.2** - Neural Engine Real-time Analysis  
*The Sovereign Observer* | Command Your Network Intelligence
