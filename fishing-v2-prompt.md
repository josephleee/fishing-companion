# 낚시친구 v2 — Full rebuild

Build a complete Korean fishing companion single-page HTML app from scratch. Save to `/Users/joseph/dev/joseph/fishing-app/fishing-app.html` (overwrite existing).

## Core tech
- Single HTML file, all CSS/JS inline
- Leaflet.js 1.9.4 + OpenStreetMap tiles
- Chart.js 4.4.1
- exifr.js (CDN) for EXIF photo extraction
- dayjs CDN
- localStorage for data
- Mobile-first responsive, Korean UI
- Emoji icons only (no icon library)
- Dark mode toggle

## Features (in priority order)

### 1. Photo Upload with EXIF
- Real photo upload via `<input type="file" accept="image/*" capture="environment">`
- Extract DateTimeOriginal + GPS from EXIF using exifr.js
- Store base64 thumbnail, show in gallery/timeline
- Photo timestamp used for catch-time analytics (not manual entry)

### 2. Species Database — 60 Korean fish
Full array with: name, seasons (months 1-12 array), preferredBait[], depth, habitat (암초/모래/갯바위/방파제/내만/외해), avgSize, minSize, запрет (closed season start-end if any).

Include: 우럭, 광어, 농어, 숭어, 참돔, 감성돔, 벵에돔, 돌돔, 쥐치, 고등어, 삼치, 방어, 부시리, 갈치, 복어(참복), 넙치, 볼락, 조기, 민어, 전갱이, 학꽁치, 꽁치, 멸치, 전어, 장어(뱀장어), 문어, 주꾸미, 낙지, 도다리, 가자미, 쏨뱅이, 노래미, 배스(검정우럭), 붕어, 잉어, 메기, 가물치, 쭈꾸미, 홍어, 아귀, 대구, 명태, 임연수어, 옥돔, 자리돔, 흑돔, 청어, 정어리, 황새치, 돛새치, 참다랑어, 가다랑어, 연어, 송어, 산천어, 빙어, 학꽁치, 망둑어, 뱀장어, 숭어, 전복, 해삼.

### 3. 4 Tabs (Bottom Nav)
Bottom tab bar with:
- 🗺️ 지도 (Map) — Leaflet map with fishing point markers, crowd indicators (🟢/🟡/🔴), point detail bottom sheet on click showing species info, tide, recommendations
- 📝 기록 (Record) — Catch logging form: species autocomplete (search from 60 DB), photo upload (EXIF extraction), size/weight, bait, location (lat/lng via click on map or geolocation), crowd level (1-5), notes, weather (selected from options: 맑음/흐림/비/눈). List of catch cards below with photo thumbnail + details.
- 📊 통계 (Stats) — Dashboard with: 4 summary cards (total catches, total species, best tide, best time), plus 7 charts: species distribution (doughnut), time-of-day success (bar, 6 buckets: 새벽/아침/오전/오후/저녁/밤), tide success (bar: 간조/썰물/밀물/만조), monthly trend (line, 12 months), heatmap (24h x 7d — use simple table with colored cells), weather success (bar: 맑음/흐림/비/눈), best time insight card ("가장 많이 잡은 시간대: ...")
- 📷 갤러리 (Gallery) — Photo grid grouped by date, searchable by species, full-screen photo viewer

### 4. Tide Calculator
- Simple sinusoidal tide prediction based on lunar calendar
- Display current tide state (간조/썰물/밀물/만조) + next high/low time
- Each fishing point shows current tide info
- Tide phase stored on each catch record for analytics

### 5. Smart Recommendations
- For each fishing point on the map, compute composite score based on:
  - Current tide phase suitability (which species bite best at current tide)
  - Season-appropriate species at that point
  - Time of day match
  - Recent activity (mock: random recent catch count)
  - Crowd level (lower = better for weekend scoring)
- Display as: distance-based sort, score badge on marker popup
- Bottom sheet tip: "이 포인트 추천: 오늘 물때와 계절에 적합한 우럭/광어가 많습니다"

### 6. Crowd Tracking
- Set crowd level (1-5) when logging a catch
- Show avg crowd per hour/day on point detail panel
- Crowd indicator on map markers: 🟢(1-2:여유) 🟡(3:보통) 🔴(4-5:붐빔)

### 7. Data Management
- Export all data as JSON download
- Import from JSON file
- Reset all data (with confirmation)
- 20 demo records seeded on first load

### 8. Map Features
- 14 Korean fishing points across the country
- User geolocation button (browser navigator.geolocation)
- Clustering for dense markers
- Current location marker
- Point detail bottom sheet on click (tide info, species, recommendations, recent catches)

## Design Requirements
- Ocean theme: deep navy (#0B1D3A), ocean blue (#0284C7), teal (#0D9488), cream (#F0F9FF)
- Smooth page transitions (slide animation)
- Bottom navigation fixed bar (mobile pattern)
- Dark mode toggle
- Cards with rounded corners, subtle shadows
- Touch-optimized (minimum 44px touch targets)
- Loading states
- Error states for geolocation failures
- No console errors

## Data Model (localStorage keys)
- `fc_catches` — [{id, species, date, time, lat, lng, photoBase64, photoTime(exif), size, weight, bait, crowd, weather, tide, notes}]
- `fc_points` — [{id, name, lat, lng, region, species[], port, avgScore}]
- `fc_species` — [{name, seasons[], baits[], depth, habitat, avgSize, closedSeason}]
- `fc_settings` — {darkMode, lastSync}
