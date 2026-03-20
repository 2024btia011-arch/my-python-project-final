from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import random

app = FastAPI(title="War-Time Crisis Support API")


# --- Request Models ---

class TruthShieldRequest(BaseModel):
    statement: str
    source: str = "unknown"


class PanicMeterRequest(BaseModel):
    message: str
    location: str = "unknown"


class InterrogateDSSRequest(BaseModel):
    query: str
    context: str = ""


# --- Endpoints ---

@app.get("/refugee-route")
def refugee_route(origin: str = "Oil Refinery", destination: str = "Relief Station 7"):
    routes = [
        {
            "path": "Northern corridor via checkpoint Alpha",
            "risk": "low",
            "estimated_hours": 6,
            "coordinates": [
                [77.5946, 12.9716],
                [77.6000, 12.9800],
                [77.6100, 12.9900],
                [77.6200, 13.0000]
            ]
        },
        {
            "path": "Eastern valley through checkpoint Bravo",
            "risk": "medium",
            "estimated_hours": 9,
            "coordinates": [
                [77.5946, 12.9716],
                [77.6050, 12.9650],
                [77.6150, 12.9700],
                [77.6300, 12.9800]
            ]
        },
        {
            "path": "Southern mountain pass via checkpoint Delta",
            "risk": "high",
            "estimated_hours": 14,
            "coordinates": [
                [77.5946, 12.9716],
                [77.5900, 12.9600],
                [77.5850, 12.9500],
                [77.5800, 12.9400]
            ]
        },
    ]

    safe_zones = {
        "Camp Horizon": [77.6250, 13.0100],
        "Relief Station 7": [77.6300, 12.9900],
        "Border Outpost Kilo": [77.5800, 12.9300]
    }

    risk_score = random.randint(10, 90)

    if risk_score < 40:
        recommended = routes[0]
    elif risk_score < 70:
        recommended = routes[1]
    else:
        recommended = routes[2]

    selected_safe_zones = random.sample(list(safe_zones.keys()), k=2)

    return {
        "origin": origin,
        "destination": destination,
        "risk_score": risk_score,
        "recommended_route": recommended,
        "safe_zones_nearby": [
            {"name": z, "coordinates": safe_zones[z]} for z in selected_safe_zones
        ],
    }


# ---------------- FRONTEND ---------------- #

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Route Planner</title>

<script src="https://api.mapbox.com/mapbox-gl-js/v2.15.0/mapbox-gl.js"></script>
<link href="https://api.mapbox.com/mapbox-gl-js/v2.15.0/mapbox-gl.css" rel="stylesheet" />

<style>
body {
  margin: 0;
  display: flex;
  font-family: Arial;
  background: #0a0f1c;
  color: #00f7ff;
}

.sidebar {
  width: 300px;
  padding: 20px;
  background: #0d1324;
}

button {
  width: 100%;
  padding: 12px;
  background: #00f7ff;
  border: none;
  cursor: pointer;
}

.card {
  margin-top: 15px;
  padding: 10px;
  background: #111a2e;
}

#map {
  flex: 1;
}
</style>
</head>

<body>

<div class="sidebar">
  <h2>Route Planner</h2>
  <button onclick="getRoute()">INITIATE SCAN</button>

  <div class="card" id="risk"></div>
  <div class="card" id="route"></div>
  <div class="card" id="time"></div>
</div>

<div id="map"></div>

<script>
mapboxgl.accessToken = "YOUR_MAPBOX_TOKEN";

const map = new mapboxgl.Map({
  container: "map",
  style: "mapbox://styles/mapbox/dark-v11",
  center: [77.5946, 12.9716],
  zoom: 12
});

async function getRoute() {
  const res = await fetch("/refugee-route");
  const data = await res.json();

  document.getElementById("risk").innerHTML = "Risk: " + data.risk_score;
  document.getElementById("route").innerHTML = data.recommended_route.path;
  document.getElementById("time").innerHTML =
    "ETA: " + data.recommended_route.estimated_hours + " hrs";

  drawRoute(data);
}

function drawRoute(data) {
  const coords = data.recommended_route.coordinates;

  const geojson = {
    type: "Feature",
    geometry: {
      type: "LineString",
      coordinates: coords
    }
  };

  if (map.getSource("route")) {
    map.getSource("route").setData(geojson);
  } else {
    map.addSource("route", { type: "geojson", data: geojson });

    map.addLayer({
      id: "route-line",
      type: "line",
      source: "route",
      paint: {
        "line-color": "#00f7ff",
        "line-width": 4,
        "line-blur": 1.5
      }
    });
  }

  // Safe zones
  data.safe_zones_nearby.forEach(zone => {
    new mapboxgl.Marker({ color: "lime" })
      .setLngLat(zone.coordinates)
      .setPopup(new mapboxgl.Popup().setText(zone.name))
      .addTo(map);
  });

  // Risk color
  if (data.risk_score > 70) {
    map.setPaintProperty("route-line", "line-color", "#ff3b3b");
  }
}
</script>

</body>
</html>
"""


@app.post("/truth-shield")
def truth_shield(body: TruthShieldRequest):
    statement = body.statement.lower()

    red_flags = ["all civilians", "no casualties", "completely safe", "total victory", "100%"]
    misinformation_keywords = ["fake", "hoax", "fabricated", "staged", "conspiracy"]
    credible_keywords = ["confirmed", "verified", "eyewitness", "documented", "report"]

    credibility_score = 50
    flags = []

    for word in red_flags:
        if word in statement:
            credibility_score -= 15
            flags.append(f"Absolute claim detected: '{word}'")

    for word in misinformation_keywords:
        if word in statement:
            credibility_score -= 20
            flags.append(f"Misinformation indicator: '{word}'")

    for word in credible_keywords:
        if word in statement:
            credibility_score += 10
            flags.append(f"Credibility indicator: '{word}'")

    credibility_score = max(0, min(100, credibility_score))

    if credibility_score >= 70:
        verdict = "Likely Credible"
    elif credibility_score >= 40:
        verdict = "Unverified — Proceed with Caution"
    else:
        verdict = "Likely Misinformation"

    return {
        "statement": body.statement,
        "source": body.source,
        "credibility_score": credibility_score,
        "verdict": verdict,
        "flags": flags,
        "recommendation": "Cross-reference with official humanitarian channels before sharing.",
    }


@app.post("/panic-meter")
def panic_meter(body: PanicMeterRequest):
    message = body.message.lower()

    high_panic_words = ["attack", "bombing", "explosion", "trapped", "dying", "fire", "shelling", "airstrike"]
    medium_panic_words = ["afraid", "scared", "danger", "fleeing", "injured", "evacuate", "help"]
    low_panic_words = ["worried", "uncertain", "waiting", "concerned", "anxious"]

    panic_level = 0
    triggers = []

    for word in high_panic_words:
        if word in message:
            panic_level += 30
            triggers.append(word)

    for word in medium_panic_words:
        if word in message:
            panic_level += 15
            triggers.append(word)

    for word in low_panic_words:
        if word in message:
            panic_level += 5
            triggers.append(word)

    panic_level = min(100, panic_level)

    if panic_level >= 70:
        severity = "CRITICAL"
        response = "Immediate emergency response required. Alert relief teams and medical units."
    elif panic_level >= 40:
        severity = "HIGH"
        response = "Urgent attention needed. Deploy support teams and provide evacuation guidance."
    elif panic_level >= 20:
        severity = "MODERATE"
        response = "Situation warrants monitoring. Provide mental health resources and safety updates."
    else:
        severity = "LOW"
        response = "Situation appears stable. Continue monitoring and offer reassurance."

    return {
        "location": body.location,
        "panic_level": panic_level,
        "severity": severity,
        "triggers_detected": triggers,
        "recommended_response": response,
        "mental_health_note": "Connect affected individuals with trauma counselors when possible.",
    }


@app.post("/interrogate-dss")
def interrogate_dss(body: InterrogateDSSRequest):
    query = body.query.lower()
    context = body.context.lower()

    dss_knowledge = {
        "food": {
            "answer": "Current food distribution is active at zones A3, B7, and C2. Priority groups: children under 5, pregnant women, elderly.",
            "confidence": 85,
        },
        "water": {
            "answer": "Potable water access points are operational at 12 confirmed locations. Boiling advisory in effect for zones marked red.",
            "confidence": 90,
        },
        "medical": {
            "answer": "Field hospitals are active at coordinates N4 and S9. Trauma units are at capacity — minor injuries are redirected to mobile clinics.",
            "confidence": 78,
        },
        "shelter": {
            "answer": "Emergency shelters are available at Camp Horizon (2,400 capacity, 61% full) and Relief Station 7 (1,800 capacity, 45% full).",
            "confidence": 92,
        },
        "evacuation": {
            "answer": "Evacuation corridors are open via northern and eastern routes. Southern corridor is temporarily suspended due to active conflict.",
            "confidence": 88,
        },
        "communication": {
            "answer": "Satellite communication hubs are available at designated safe zones. Local radio broadcasts on 104.7 FM for emergency updates.",
            "confidence": 80,
        },
    }

    matched_topic = None
    for keyword in dss_knowledge:
        if keyword in query or keyword in context:
            matched_topic = keyword
            break

    if matched_topic:
        result = dss_knowledge[matched_topic]
        return {
            "query": body.query,
            "topic": matched_topic,
            "answer": result["answer"],
            "confidence": result["confidence"],
            "source": "Decision Support System — Humanitarian Operations Database",
            "last_updated": "2026-03-18T00:00:00Z",
        }
    else:
        return {
            "query": body.query,
            "topic": "unknown",
            "answer": "No specific data found for this query. Please contact your field coordinator or consult the humanitarian command center.",
            "confidence": 0,
            "source": "Decision Support System",
            "last_updated": "2026-03-18T00:00:00Z",
        }
