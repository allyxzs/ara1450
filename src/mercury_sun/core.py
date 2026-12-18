"""Mercury orbit math: Kepler solver + approximate elements (JPL-style)."""
import math
from datetime import date, timedelta

A_AU = 0.38709927          # semi-major axis
ECC = 0.20563593           # eccentricity
PERIHELION_LON = 77.45779628   # longitude of perihelion, deg (J2000)
MEAN_LON_0 = 252.25032350      # mean longitude at J2000, deg
MEAN_MOTION = 4.09233445       # deg/day
EARTH_LON_0 = 100.46457166
EARTH_MOTION = 0.98564736
TRANSITS = [date(2019,11,11), date(2032,11,13), date(2039,11,7), date(2049,5,7),
            date(2052,11,9), date(2062,5,10), date(2065,11,11)]

def _days_since_j2000(d):
    return (d - date(2000,1,1)).days - 0.5

def kepler_E(mean_anomaly_rad, ecc=ECC):
    E = mean_anomaly_rad
    for _ in range(60):
        delta = (E - ecc*math.sin(E) - mean_anomaly_rad) / (1 - ecc*math.cos(E))
        E -= delta
        if abs(delta) < 1e-12:
            break
    return E

def mercury_state(d):
    """Approximate state of Mercury on date d (date object)."""
    t = _days_since_j2000(d)
    M = math.radians((MEAN_LON_0 - PERIHELION_LON + MEAN_MOTION*t) % 360.0)
    E = kepler_E(M)
    nu = 2*math.atan2(math.sqrt(1+ECC)*math.sin(E/2), math.sqrt(1-ECC)*math.cos(E/2))
    r = A_AU*(1 - ECC*math.cos(E))                       # heliocentric distance, AU
    lon = math.radians(PERIHELION_LON) + nu              # heliocentric longitude
    mx, my = r*math.cos(lon), r*math.sin(lon)
    elon = math.radians((EARTH_LON_0 + EARTH_MOTION*t) % 360.0)
    ex, ey = math.cos(elon), math.sin(elon)              # Earth at 1 AU (circular approx)
    gx, gy = mx-ex, my-ey
    geo = math.hypot(gx, gy)
    # elongation: angle Sun-Earth-Mercury
    cos_el = (-ex*gx - ey*gy) / geo
    elongation = math.degrees(math.acos(max(-1.0, min(1.0, cos_el))))
    # side: cross product of Earth->Sun and Earth->Mercury (z); east = evening
    cross = (-ex)*gy - (-ey)*gx
    side = "east" if cross > 0 else "west"
    # phase angle Sun-Mercury-Earth
    cos_ph = ((-mx)*(-gx) + (-my)*(-gy)) / (r*geo)
    phase = (1 + max(-1.0, min(1.0, cos_ph))) / 2 * 100.0
    return {
        "date": d.isoformat(),
        "elongation_deg": round(elongation, 2),
        "side": side,
        "phase_pct": round(phase, 1),
        "distance_au": round(r, 4),
        "earth_distance_au": round(geo, 4),
        "angular_diameter_arcsec": round(6.74/geo, 2),
        "true_anomaly_deg": round(math.degrees(nu) % 360.0, 2),
    }

def next_greatest_elongation(start, days=200):
    """Scan daily for the widest elongation in the window."""
    best = None
    for i in range(max(1, days)+1):
        s = mercury_state(start + timedelta(days=i))
        if best is None or s["elongation_deg"] > best["elongation_deg"]:
            best = s
    return best

def next_transit(after):
    for t in TRANSITS:
        if t > after:
            return t.isoformat()
    return "after 2065 (see catalogues)"

def plan(payload):
    d = date.fromisoformat(str(payload.get("date", "2026-12-18"))[:10])
    days = int(payload.get("days", 120))
    if not 1 <= days <= 730:
        raise ValueError("days must be between 1 and 730")
    s = mercury_state(d)
    nxt = next_greatest_elongation(d, days)
    if s["elongation_deg"] < 12:
        verdict = "glare"
    elif s["elongation_deg"] >= 24:
        verdict = "excellent"
    else:
        verdict = "evening" if s["side"] == "east" else "morning"
    s.update({
        "next_elongation": f"{nxt['elongation_deg']}° · {nxt['date']} ({nxt['side']})",
        "next_transit": next_transit(d),
        "verdict": verdict,
    })
    return s

def demo():
    return plan({"date": "2026-12-18", "days": 120})

def grafico_svg():
    start = date(2026,12,18); W,H = 900,360; pts = []
    vals = [mercury_state(start+timedelta(days=i))["elongation_deg"] for i in range(176)]
    for i,v in enumerate(vals):
        x = 60 + i*(W-100)/175; y = H-50 - v/30*(H-110)
        pts.append(f"{x:.1f},{y:.1f}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
      f'<rect width="{W}" height="{H}" fill="#07090f"/>'
      f'<text x="60" y="36" fill="#fde047" font-family="sans-serif" font-size="20" font-weight="bold">Mercury elongation — 175 days from 2026-12-18</text>'
      f'<line x1="60" y1="{H-50}" x2="{W-40}" y2="{H-50}" stroke="#475569"/>'
      f'<polyline fill="none" stroke="#fde047" stroke-width="3" points="{" ".join(pts)}"/>'
      f'<text x="60" y="{H-18}" fill="#94a3b8" font-family="sans-serif" font-size="13">degrees from the Sun · ARA 1450</text></svg>\n')
