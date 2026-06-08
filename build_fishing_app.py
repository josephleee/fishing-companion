#!/usr/bin/env python3
"""Build the Korean fishing companion SPA HTML file."""
import os
import html as html_mod

def build_html():
    lines = []
    
    # ===== DOCTYPE & HEAD =====
    lines.append("""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no">
<title>낚시친구 v2</title>
<meta name="theme-color" content="#0B1D3A">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<!-- CDN Libraries -->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/exifr@7.1.3/dist/lite.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/dayjs@1.11.10/dayjs.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/dayjs@1.11.10/plugin/lunarPhase.js"></script>
<style>
""")
    
    # ===== CSS =====
    lines.append(r"""/* ===== CSS Variables ===== */
:root {
  --bg-primary: #0B1D3A;
  --bg-secondary: #112240;
  --bg-card: #1A2D4A;
  --bg-surface: #233554;
  --text-primary: #E2E8F0;
  --text-secondary: #94A3B8;
  --text-muted: #64748B;
  --accent: #0284C7;
  --accent-light: #38BDF8;
  --teal: #0D9488;
  --teal-light: #2DD4BF;
  --cream: #F0F9FF;
  --success: #22C55E;
  --warning: #F59E0B;
  --danger: #EF4444;
  --border: #1E3A5F;
  --shadow: rgba(0,0,0,0.3);
  --nav-height: 64px;
  --header-height: 56px;
  --safe-bottom: env(safe-area-inset-bottom, 0px);
  --radius: 12px;
  --radius-sm: 8px;
  --transition: 0.3s cubic-bezier(0.4,0,0.2,1);
}

[data-theme="light"] {
  --bg-primary: #F0F9FF;
  --bg-secondary: #E0F2FE;
  --bg-card: #FFFFFF;
  --bg-surface: #F8FAFC;
  --text-primary: #0F172A;
  --text-secondary: #475569;
  --text-muted: #94A3B8;
  --border: #CBD5E1;
  --shadow: rgba(0,0,0,0.08);
}

*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}
body{
  background:var(--bg-primary);color:var(--text-primary);
  -webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;
  transition:background var(--transition),color var(--transition);
}
button,input,select,textarea{font-family:inherit;font-size:inherit;color:inherit}
input,select,textarea{background:var(--bg-surface);border:1px solid var(--border);border-radius:var(--radius-sm);padding:10px 14px;width:100%;color:var(--text-primary);transition:border var(--transition);}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--accent)}
button{cursor:pointer;border:none;background:none;touch-action:manipulation}
a{color:var(--accent-light);text-decoration:none}

/* ===== Header ===== */
.header{
  position:fixed;top:0;left:0;right:0;height:var(--header-height);
  background:var(--bg-secondary);border-bottom:1px solid var(--border);
  display:flex;align-items:center;justify-content:space-between;
  padding:0 16px;z-index:1000;transition:background var(--transition);
}
.header h1{font-size:18px;font-weight:700;display:flex;align-items:center;gap:8px}
.header h1 span{color:var(--accent-light)}
.header-actions{display:flex;gap:8px;align-items:center}
.header-btn{
  width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  background:var(--bg-surface);font-size:18px;transition:all var(--transition);
}
.header-btn:active{transform:scale(0.9)}

/* ===== Pages ===== */
.page-container{
  position:fixed;top:var(--header-height);left:0;right:0;
  bottom:calc(var(--nav-height) + var(--safe-bottom));
  overflow:hidden;
}
.page{
  position:absolute;top:0;left:0;right:0;bottom:0;
  overflow-y:auto;overflow-x:hidden;
  padding:16px;padding-bottom:80px;
  background:var(--bg-primary);
  transform:translateX(100%);transition:transform 0.35s cubic-bezier(0.4,0,0.2,1);
  -webkit-overflow-scrolling:touch;
}
.page.active{transform:translateX(0)}
.page.exit-left{transform:translateX(-30%)}
.page::-webkit-scrollbar{width:4px}
.page::-webkit-scrollbar-thumb{background:var(--text-muted);border-radius:4px}

/* ===== Bottom Nav ===== */
.bottom-nav{
  position:fixed;bottom:0;left:0;right:0;
  height:calc(var(--nav-height) + var(--safe-bottom));
  padding-bottom:var(--safe-bottom);
  background:var(--bg-secondary);border-top:1px solid var(--border);
  display:flex;align-items:stretch;z-index:1000;
  transition:background var(--transition);
}
.nav-item{
  flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:2px;font-size:10px;color:var(--text-muted);transition:all var(--transition);
  padding:4px 0;min-height:44px;position:relative;
}
.nav-item .nav-icon{font-size:20px;transition:transform var(--transition)}
.nav-item.active{color:var(--accent-light)}
.nav-item.active .nav-icon{transform:scale(1.1)}
.nav-item:active{opacity:0.7}
.nav-badge{
  position:absolute;top:2px;right:50%;transform:translateX(16px);
  background:var(--danger);color:#fff;font-size:9px;padding:1px 5px;
  border-radius:10px;font-weight:700;
}

/* ===== Cards ===== */
.card{
  background:var(--bg-card);border-radius:var(--radius);
  padding:16px;margin-bottom:12px;
  box-shadow:0 2px 8px var(--shadow);
  transition:all var(--transition);
}

/* ===== Map ===== */
#map{width:100%;height:100%;border-radius:var(--radius)}
.map-container{position:relative;height:100%;min-height:300px;border-radius:var(--radius);overflow:hidden}
.map-geo-btn{
  position:absolute;bottom:20px;right:10px;z-index:1000;
  width:44px;height:44px;border-radius:50%;
  background:#fff;color:#333;
  display:flex;align-items:center;justify-content:center;
  font-size:20px;box-shadow:0 2px 8px rgba(0,0,0,0.3);
}

/* ===== Bottom Sheet ===== */
.bottom-sheet-overlay{
  position:fixed;inset:0;background:rgba(0,0,0,0.5);z-index:2000;
  opacity:0;pointer-events:none;transition:opacity var(--transition);
}
.bottom-sheet-overlay.show{opacity:1;pointer-events:all}
.bottom-sheet{
  position:fixed;bottom:0;left:0;right:0;z-index:2001;
  background:var(--bg-card);border-radius:16px 16px 0 0;
  max-height:70vh;overflow-y:auto;
  transform:translateY(100%);transition:transform 0.35s cubic-bezier(0.4,0,0.2,1);
  padding:16px;padding-bottom:calc(16px + var(--safe-bottom));
}
.bottom-sheet.show{transform:translateY(0)}
.bs-handle{
  width:40px;height:4px;border-radius:4px;background:var(--text-muted);
  margin:0 auto 16px;
}
.bs-title{font-size:18px;font-weight:700;margin-bottom:12px}
.bs-close{
  position:absolute;top:12px;right:12px;width:36px;height:36px;
  border-radius:50%;display:flex;align-items:center;justify-content:center;
  background:var(--bg-surface);font-size:18px;
}

/* ===== Record Form ===== */
.form-group{margin-bottom:14px}
.form-label{display:block;font-size:13px;font-weight:600;color:var(--text-secondary);margin-bottom:4px}
.form-row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.photo-upload{
  border:2px dashed var(--border);border-radius:var(--radius);
  padding:24px;text-align:center;cursor:pointer;transition:all var(--transition);
}
.photo-upload:hover{border-color:var(--accent);background:var(--bg-surface)}
.photo-upload.has-photo{border-style:solid;padding:8px}
.photo-upload img{max-width:100%;max-height:200px;border-radius:var(--radius-sm);object-fit:contain}
.photo-upload .upload-icon{font-size:36px;display:block;margin-bottom:8px}
.photo-upload .upload-text{font-size:13px;color:var(--text-muted)}

/* ===== Autocomplete ===== */
.autocomplete-wrap{position:relative}
.autocomplete-results{
  position:absolute;top:100%;left:0;right:0;z-index:100;
  background:var(--bg-card);border:1px solid var(--border);
  border-radius:0 0 var(--radius-sm) var(--radius-sm);
  max-height:200px;overflow-y:auto;display:none;
}
.autocomplete-results.show{display:block}
.ac-item{
  padding:10px 14px;cursor:pointer;display:flex;justify-content:space-between;
  align-items:center;border-bottom:1px solid var(--border);font-size:14px;
}
.ac-item:last-child{border-bottom:none}
.ac-item:active{background:var(--bg-surface)}
.ac-item .ac-habitat{font-size:11px;color:var(--text-muted)}

/* ===== Catch Cards ===== */
.catch-card{
  background:var(--bg-card);border-radius:var(--radius);
  margin-bottom:10px;overflow:hidden;display:flex;
  box-shadow:0 1px 4px var(--shadow);transition:all var(--transition);
}
.catch-card:active{transform:scale(0.98)}
.catch-thumb{
  width:80px;min-height:80px;background:var(--bg-surface);
  display:flex;align-items:center;justify-content:center;
  font-size:28px;flex-shrink:0;
}
.catch-thumb img{width:100%;height:100%;object-fit:cover}
.catch-info{padding:10px 12px;flex:1;min-width:0}
.catch-info .ci-species{font-weight:700;font-size:15px;margin-bottom:2px}
.catch-info .ci-meta{font-size:12px;color:var(--text-secondary);display:flex;flex-wrap:wrap;gap:4px 8px}
.catch-info .ci-meta span{display:inline-flex;align-items:center;gap:2px}

/* ===== Stats ===== */
.stats-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:16px}
.stat-card{
  background:var(--bg-card);border-radius:var(--radius);padding:14px;text-align:center;
  box-shadow:0 1px 4px var(--shadow);transition:all var(--transition);
}
.stat-card .sc-value{font-size:24px;font-weight:800;color:var(--accent-light);margin:4px 0}
.stat-card .sc-label{font-size:12px;color:var(--text-muted)}
.stat-card .sc-icon{font-size:24px}
.chart-wrap{background:var(--bg-card);border-radius:var(--radius);padding:14px;margin-bottom:12px}
.chart-wrap h3{font-size:14px;margin-bottom:8px;color:var(--text-secondary)}
.chart-canvas{width:100% !important;height:200px !important;max-height:200px}
.insight-card{
  background:linear-gradient(135deg,var(--accent),var(--teal));
  border-radius:var(--radius);padding:16px;color:#fff;margin-bottom:12px;
}
.insight-card .ic-label{font-size:12px;opacity:.8;margin-bottom:4px}
.insight-card .ic-value{font-size:20px;font-weight:700}

/* ===== Gallery ===== */
.gallery-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}
.gallery-item{
  aspect-ratio:1;background:var(--bg-surface);border-radius:4px;
  overflow:hidden;cursor:pointer;position:relative;
}
.gallery-item img{width:100%;height:100%;object-fit:cover}
.gallery-item .gi-overlay{
  position:absolute;bottom:0;left:0;right:0;
  background:linear-gradient(transparent,rgba(0,0,0,.7));
  padding:4px 6px;font-size:11px;color:#fff;
}
.gallery-date{
  font-size:14px;font-weight:700;margin:12px 0 6px;padding:0 4px;
}
.fullscreen-viewer{
  position:fixed;inset:0;background:rgba(0,0,0,.95);z-index:3000;
  display:flex;align-items:center;justify-content:center;
  opacity:0;pointer-events:none;transition:opacity var(--transition);
}
.fullscreen-viewer.show{opacity:1;pointer-events:all}
.fullscreen-viewer img{max-width:95%;max-height:90%;object-fit:contain;border-radius:var(--radius-sm)}
.fs-close{
  position:absolute;top:16px;right:16px;width:44px;height:44px;
  border-radius:50%;background:rgba(255,255,255,.2);color:#fff;
  display:flex;align-items:center;justify-content:center;font-size:22px;
}

/* ===== Modal ===== */
.modal-overlay{
  position:fixed;inset:0;background:rgba(0,0,0,.6);z-index:2500;
  display:flex;align-items:center;justify-content:center;
  opacity:0;pointer-events:none;transition:opacity var(--transition);
  padding:24px;
}
.modal-overlay.show{opacity:1;pointer-events:all}
.modal-box{
  background:var(--bg-card);border-radius:var(--radius);
  padding:24px;max-width:380px;width:100%;
  transform:scale(.9);transition:transform var(--transition);
}
.modal-overlay.show .modal-box{transform:scale(1)}
.modal-title{font-size:18px;font-weight:700;margin-bottom:8px}
.modal-text{font-size:14px;color:var(--text-secondary);margin-bottom:20px;line-height:1.5}
.modal-actions{display:flex;gap:10px;justify-content:flex-end}
.modal-actions button{
  padding:10px 20px;border-radius:var(--radius-sm);font-weight:600;font-size:14px;
}
.btn-dismiss{background:var(--bg-surface);color:var(--text-primary)}
.btn-danger{background:var(--danger);color:#fff}
.btn-primary{background:var(--accent);color:#fff}

/* ===== Data Management ===== */
.dm-item{
  display:flex;align-items:center;justify-content:space-between;
  padding:14px 0;border-bottom:1px solid var(--border);
}
.dm-item:last-child{border-bottom:none}
.dm-item .dm-label{font-size:14px}
.dm-item .dm-desc{font-size:12px;color:var(--text-muted);margin-top:2px}
.dm-item button{
  padding:8px 16px;border-radius:var(--radius-sm);font-size:13px;font-weight:600;
  background:var(--accent);color:#fff;white-space:nowrap;
}

/* ===== Search/Filter ===== */
.search-bar{
  display:flex;gap:8px;margin-bottom:12px;
}
.search-bar input{flex:1}

/* ===== Tags ===== */
.tag{
  display:inline-flex;align-items:center;gap:4px;
  padding:3px 8px;border-radius:12px;font-size:11px;font-weight:600;
  background:var(--bg-surface);color:var(--text-secondary);
}
.tag-teal{background:rgba(13,148,136,.15);color:var(--teal-light)}

/* ===== Loader ===== */
.loader{
  display:flex;align-items:center;justify-content:center;padding:40px;
  flex-direction:column;gap:12px;color:var(--text-muted);
}
.spinner{width:32px;height:32px;border:3px solid var(--border);border-top-color:var(--accent);border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}

/* ===== Empty State ===== */
.empty-state{text-align:center;padding:48px 16px;color:var(--text-muted)}
.empty-state .es-icon{font-size:48px;margin-bottom:12px}
.empty-state .es-text{font-size:15px;margin-bottom:8px}

/* ===== Toggle Switch ===== */
.toggle{position:relative;width:48px;height:26px;display:inline-block}
.toggle input{display:none}
.toggle-slider{
  position:absolute;inset:0;background:var(--text-muted);border-radius:13px;
  transition:all var(--transition);cursor:pointer;
}
.toggle-slider::before{
  content:'';position:absolute;width:22px;height:22px;border-radius:50%;
  background:#fff;top:2px;left:2px;transition:all var(--transition);
}
.toggle input:checked + .toggle-slider{background:var(--accent)}
.toggle input:checked + .toggle-slider::before{transform:translateX(22px)}

/* ===== Responsive ===== */
@media(min-width:768px){
  .page{padding:24px;padding-bottom:80px;max-width:800px;margin:0 auto}
  .stats-grid{grid-template-columns:repeat(4,1fr)}
  .gallery-grid{grid-template-columns:repeat(4,1fr)}
}

/* ===== Misc ===== */
.text-center{text-align:center}
.mt-8{margin-top:8px}
.mb-8{margin-bottom:8px}
.flex{display:flex}
.flex-between{display:flex;justify-content:space-between;align-items:center}
.gap-8{gap:8px}
.gap-4{gap:4px}
.truncate{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.crowd-dots{display:flex;gap:4px}
.crowd-dot{width:12px;height:12px;border-radius:50%;background:var(--border)}
.crowd-dot.filled{background:var(--warning)}
.crowd-dot.filled.green{background:var(--success)}
.crowd-dot.filled.red{background:var(--danger)}
</style>
</head>
<body>
""")
    
    # ===== HEADER =====
    lines.append("""
<!-- Header -->
<header class="header">
  <h1><span>🎣</span> 낚시친구</h1>
  <div class="header-actions">
    <button class="header-btn" onclick="toggleDarkMode()" id="darkToggleBtn" title="다크모드">🌙</button>
    <button class="header-btn" onclick="showDataMgmt()" title="데이터 관리">⚙️</button>
  </div>
</header>
""")
    
    # ===== PAGE CONTAINER =====
    lines.append('<div class="page-container">')
    
    # Page 1: Map
    lines.append("""
<!-- Map Page -->
<div class="page active" id="page-map">
  <div class="map-container" id="mapContainer">
    <div id="map"></div>
    <button class="map-geo-btn" onclick="locateMe()" title="내 위치">📍</button>
  </div>
</div>
""")
    
    # Page 2: Record
    lines.append("""
<!-- Record Page -->
<div class="page" id="page-record">
  <div class="card">
    <h2 style="font-size:16px;margin-bottom:12px">📝 새 기록</h2>
    
    <div class="form-group">
      <label class="form-label">📸 사진 업로드 (EXIF 자동 추출)</label>
      <div class="photo-upload" id="photoUpload" onclick="document.getElementById('photoInput').click()">
        <span class="upload-icon" id="uploadIcon">📷</span>
        <span class="upload-text" id="uploadText">사진을 선택하세요<br><small>촬영 시간 & GPS 자동 추출</small></span>
        <img id="photoPreview" style="display:none">
      </div>
      <input type="file" id="photoInput" accept="image/*" capture="environment" style="display:none" onchange="handlePhotoUpload(event)">
    </div>
    
    <div class="form-group">
      <label class="form-label">🐟 어종</label>
      <div class="autocomplete-wrap">
        <input type="text" id="speciesInput" placeholder="어종 검색..." oninput="searchSpecies(this.value)" onfocus="searchSpecies(this.value)">
        <div class="autocomplete-results" id="speciesResults"></div>
      </div>
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label class="form-label">📏 크기 (cm)</label>
        <input type="number" id="sizeInput" placeholder="0" min="0" step="0.1">
      </div>
      <div class="form-group">
        <label class="form-label">⚖️ 무게 (kg)</label>
        <input type="number" id="weightInput" placeholder="0" min="0" step="0.1">
      </div>
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label class="form-label">🪱 미끼</label>
        <input type="text" id="baitInput" placeholder="사용한 미끼" list="baitList">
        <datalist id="baitList">
          <option value="새우"><option value="갯지렁이"><option value="크릴"><option value="오징어">
          <option value="멸치"><option value="워커"><option value="미노우"><option value="지그헤드">
          <option value="에기"><option value="바늘"><option value="떡밥"><option value="옥수수">
        </datalist>
      </div>
      <div class="form-group">
        <label class="form-label">🌤️ 날씨</label>
        <select id="weatherInput">
          <option value="맑음">☀️ 맑음</option>
          <option value="흐림">☁️ 흐림</option>
          <option value="비">🌧️ 비</option>
          <option value="눈">❄️ 눈</option>
        </select>
      </div>
    </div>
    
    <div class="form-group">
      <label class="form-label">👥 혼잡도</label>
      <div style="display:flex;gap:8px" id="crowdSelector">
        <button class="crowd-btn" data-level="1" onclick="setCrowd(1)">😌 1</button>
        <button class="crowd-btn" data-level="2" onclick="setCrowd(2)">🙂 2</button>
        <button class="crowd-btn" data-level="3" onclick="setCrowd(3)" style="background:var(--bg-surface)">😐 3</button>
        <button class="crowd-btn" data-level="4" onclick="setCrowd(4)">😟 4</button>
        <button class="crowd-btn" data-level="5" onclick="setCrowd(5)">😫 5</button>
      </div>
    </div>
    
    <div class="form-group">
      <label class="form-label">📍 위치</label>
      <div style="display:flex;gap:8px;align-items:center">
        <input type="text" id="locationDisplay" placeholder="지도에서 클릭 또는 GPS" readonly style="flex:1;background:var(--bg-surface);cursor:pointer" onclick="switchToMap()">
        <button onclick="getLocation()" style="padding:10px 12px;background:var(--accent);color:#fff;border-radius:var(--radius-sm);font-size:14px">📍 GPS</button>
      </div>
    </div>
    
    <div class="form-group">
      <label class="form-label">📝 메모</label>
      <textarea id="notesInput" rows="2" placeholder="추가 메모..." style="resize:none"></textarea>
    </div>
    
    <button onclick="saveCatch()" style="width:100%;padding:14px;background:linear-gradient(135deg,var(--accent),var(--teal));color:#fff;border-radius:var(--radius);font-size:16px;font-weight:700;margin-top:4px">
      🎣 기록 저장
    </button>
  </div>
  
  <div class="flex-between" style="margin:16px 0 8px">
    <h2 style="font-size:16px">📋 최근 기록</h2>
    <button onclick="document.getElementById('statsSearchInput').value='';filterCatches()" style="font-size:12px;color:var(--text-muted)">전체보기</button>
  </div>
  <div id="catchList"></div>
</div>
""")
    
    # Page 3: Stats
    lines.append("""
<!-- Stats Page -->
<div class="page" id="page-stats">
  <div id="statsContent">
    <div class="loader"><div class="spinner"></div><span>차트 로딩 중...</span></div>
  </div>
</div>
""")
    
    # Page 4: Gallery
    lines.append("""
<!-- Gallery Page -->
<div class="page" id="page-gallery">
  <div class="search-bar">
    <input type="text" id="gallerySearch" placeholder="🔍 어종으로 검색..." oninput="renderGallery()">
  </div>
  <div id="galleryContent">
    <div class="empty-state"><div class="es-icon">📷</div><div class="es-text">사진이 없습니다</div><div style="font-size:13px;color:var(--text-muted)">기록에 사진을 추가하면 여기에 표시됩니다</div></div>
  </div>
</div>
""")
    
    lines.append('</div>')  # page-container
    
    # ===== BOTTOM NAV =====
    lines.append("""
<!-- Bottom Nav -->
<nav class="bottom-nav" id="bottomNav">
  <button class="nav-item active" onclick="switchTab('map')" data-tab="map">
    <span class="nav-icon">🗺️</span><span>지도</span>
  </button>
  <button class="nav-item" onclick="switchTab('record')" data-tab="record">
    <span class="nav-icon">📝</span><span>기록</span>
  </button>
  <button class="nav-item" onclick="switchTab('stats')" data-tab="stats">
    <span class="nav-icon">📊</span><span>통계</span>
  </button>
  <button class="nav-item" onclick="switchTab('gallery')" data-tab="gallery">
    <span class="nav-icon">📷</span><span>갤러리</span>
    <span class="nav-badge" id="galleryBadge" style="display:none">0</span>
  </button>
</nav>
""")
    
    # ===== BOTTOM SHEET =====
    lines.append("""
<!-- Bottom Sheet -->
<div class="bottom-sheet-overlay" id="bsOverlay" onclick="hideBottomSheet()"></div>
<div class="bottom-sheet" id="bottomSheet">
  <div class="bs-handle"></div>
  <button class="bs-close" onclick="hideBottomSheet()">✕</button>
  <div class="bs-title" id="bsTitle">포인트 정보</div>
  <div id="bsContent"></div>
</div>
""")
    
    # ===== FULLSCREEN VIEWER =====
    lines.append("""
<!-- Fullscreen Viewer -->
<div class="fullscreen-viewer" id="fsViewer" onclick="closeFullscreen()">
  <button class="fs-close" onclick="closeFullscreen()">✕</button>
  <img id="fsImage" src="" alt="전체화면">
</div>
""")
    
    # ===== MODAL =====
    lines.append("""
<!-- Modal -->
<div class="modal-overlay" id="modalOverlay">
  <div class="modal-box">
    <div class="modal-title" id="modalTitle">알림</div>
    <div class="modal-text" id="modalText">내용</div>
    <div class="modal-actions" id="modalActions">
      <button class="btn-dismiss" onclick="hideModal()">취소</button>
      <button class="btn-primary" id="modalConfirmBtn" onclick="hideModal()">확인</button>
    </div>
  </div>
</div>
""")
    
    # ===== DATA MANAGEMENT MODAL =====
    lines.append("""
<!-- Data Management Modal -->
<div class="modal-overlay" id="dataMgmtOverlay">
  <div class="modal-box" style="max-width:420px">
    <div class="modal-title">⚙️ 데이터 관리</div>
    <div style="margin:16px 0">
      <div class="dm-item">
        <div><div class="dm-label">📤 데이터 내보내기</div><div class="dm-desc">JSON 파일로 저장</div></div>
        <button onclick="exportData()">내보내기</button>
      </div>
      <div class="dm-item">
        <div><div class="dm-label">📥 데이터 가져오기</div><div class="dm-desc">JSON 파일 불러오기</div></div>
        <button onclick="document.getElementById('importInput').click()">가져오기</button>
      </div>
      <input type="file" id="importInput" accept=".json" style="display:none" onchange="importData(event)">
      <div class="dm-item">
        <div><div class="dm-label" style="color:var(--danger)">🗑️ 전체 데이터 초기화</div><div class="dm-desc">모든 기록이 삭제됩니다</div></div>
        <button onclick="confirmReset()" style="background:var(--danger)">초기화</button>
      </div>
    </div>
    <div class="modal-actions">
      <button class="btn-dismiss" onclick="hideDataMgmt()">닫기</button>
    </div>
  </div>
</div>
""")
    
    # ===== SCRIPTS =====
    lines.append("""
<script>
// ===== APP STATE =====
const APP = {
  selectedCrowd: 3,
  selectedSpecies: null,
  selectedLat: null,
  selectedLng: null,
  photoData: null,
  photoTime: null,
  currentTab: 'map',
  map: null,
  markers: [],
  charts: {},
  crowdLayer: null
};

// ===== SPECIES DATABASE (60 Korean Fish) =====
const SPECIES_DB = [
  {id:1,name:'우럭',seasons:[3,4,5,6,7,8,9,10,11],baits:['새우','갯지렁이','에기'],depth:'5-30m',habitat:'암초',avgSize:30,minSize:20,closed:null},
  {id:2,name:'광어',seasons:[4,5,6,7,8,9,10],baits:['새우','멸치','크릴','지그헤드'],depth:'10-50m',habitat:'모래',avgSize:45,minSize:30,closed:null},
  {id:3,name:'농어',seasons:[5,6,7,8,9,10],baits:['새우','갯지렁이','워커','미노우'],depth:'3-20m',habitat:'방파제',avgSize:40,minSize:25,closed:null},
  {id:4,name:'숭어',seasons:[4,5,6,7,8,9,10,11],baits:['떡밥','갯지렁이','크릴'],depth:'2-15m',habitat:'내만',avgSize:35,minSize:20,closed:null},
  {id:5,name:'참돔',seasons:[5,6,7,8,9],baits:['새우','갯지렁이','오징어'],depth:'15-50m',habitat:'암초',avgSize:35,minSize:25,closed:null},
  {id:6,name:'감성돔',seasons:[4,5,6,7,8,9,10,11],baits:['새우','갯지렁이','크릴'],depth:'5-30m',habitat:'갯바위',avgSize:28,minSize:20,closed:null},
  {id:7,name:'벵에돔',seasons:[6,7,8,9,10],baits:['새우','갯지렁이','오징어'],depth:'10-40m',habitat:'갯바위',avgSize:35,minSize:25,closed:null},
  {id:8,name:'돌돔',seasons:[5,6,7,8,9],baits:['새우','게','조개'],depth:'5-25m',habitat:'암초',avgSize:30,minSize:20,closed:null},
  {id:9,name:'쥐치',seasons:[5,6,7,8,9,10],baits:['새우','갯지렁이','오징어'],depth:'10-40m',habitat:'암초',avgSize:22,minSize:15,closed:null},
  {id:10,name:'고등어',seasons:[4,5,6,7,8,9,10,11],baits:['멸치','크릴','지그헤드'],depth:'10-50m',habitat:'외해',avgSize:35,minSize:25,closed:null},
  {id:11,name:'삼치',seasons:[5,6,7,8,9,10],baits:['멸치','워커','지그헤드'],depth:'10-40m',habitat:'외해',avgSize:50,minSize:35,closed:null},
  {id:12,name:'방어',seasons:[10,11,12,1,2,3],baits:['멸치','오징어','지그헤드'],depth:'20-60m',habitat:'외해',avgSize:60,minSize:40,closed:null},
  {id:13,name:'부시리',seasons:[6,7,8,9,10],baits:['멸치','워커','미노우'],depth:'15-40m',habitat:'외해',avgSize:55,minSize:35,closed:null},
  {id:14,name:'갈치',seasons:[6,7,8,9,10,11],baits:['멸치','오징어','에기'],depth:'20-80m',habitat:'외해',avgSize:60,minSize:30,closed:null},
  {id:15,name:'참복',seasons:[4,5,6,7,8,9,10,11],baits:['새우','갯지렁이','조개'],depth:'10-40m',habitat:'모래',avgSize:30,minSize:20,closed:null},
  {id:16,name:'넙치',seasons:[4,5,6,7,8,9,10],baits:['새우','멸치','크릴'],depth:'10-50m',habitat:'모래',avgSize:45,minSize:30,closed:null},
  {id:17,name:'볼락',seasons:[3,4,5,6,7,8,9,10,11],baits:['새우','갯지렁이','에기'],depth:'5-30m',habitat:'암초',avgSize:22,minSize:15,closed:null},
  {id:18,name:'조기',seasons:[4,5,6,7,8,9,10],baits:['새우','갯지렁이','크릴'],depth:'10-40m',habitat:'모래',avgSize:25,minSize:15,closed:null},
  {id:19,name:'민어',seasons:[5,6,7,8,9],baits:['새우','갯지렁이','오징어'],depth:'10-50m',habitat:'모래',avgSize:40,minSize:25,closed:null},
  {id:20,name:'전갱이',seasons:[5,6,7,8,9,10],baits:['멸치','크릴','지그헤드'],depth:'10-40m',habitat:'외해',avgSize:25,minSize:15,closed:null},
  {id:21,name:'학꽁치',seasons:[5,6,7,8,9],baits:['멸치','크릴','작은지그'],depth:'5-20m',habitat:'외해',avgSize:30,minSize:20,closed:null},
  {id:22,name:'꽁치',seasons:[6,7,8,9,10],baits:['멸치','크릴','작은지그'],depth:'10-30m',habitat:'외해',avgSize:25,minSize:15,closed:null},
  {id:23,name:'멸치',seasons:[5,6,7,8,9,10],baits:['크릴','작은바늘'],depth:'5-30m',habitat:'외해',avgSize:12,minSize:8,closed:null},
  {id:24,name:'전어',seasons:[6,7,8,9,10],baits:['떡밥','갯지렁이','크릴'],depth:'5-25m',habitat:'내만',avgSize:18,minSize:12,closed:null},
  {id:25,name:'뱀장어',seasons:[6,7,8,9,10],baits:['새우','갯지렁이','오징어'],depth:'3-15m',habitat:'내만',avgSize:50,minSize:30,closed:[5,6]},
  {id:26,name:'문어',seasons:[5,6,7,8,9,10,11],baits:['에기','갯지렁이','조개'],depth:'5-30m',habitat:'암초',avgSize:40,minSize:20,closed:null},
  {id:27,name:'주꾸미',seasons:[3,4,5,6,7,8,9,10],baits:['에기','갯지렁이','새우'],depth:'5-20m',habitat:'암초',avgSize:15,minSize:8,closed:null},
  {id:28,name:'낙지',seasons:[4,5,6,7,8,9,10,11],baits:['갯지렁이','에기','새우'],depth:'3-15m',habitat:'갯벌',avgSize:30,minSize:15,closed:null},
  {id:29,name:'도다리',seasons:[3,4,5,6,7,8,9,10],baits:['새우','갯지렁이','크릴'],depth:'5-30m',habitat:'모래',avgSize:25,minSize:15,closed:null},
  {id:30,name:'가자미',seasons:[4,5,6,7,8,9,10],baits:['새우','갯지렁이','크릴'],depth:'10-50m',habitat:'모래',avgSize:30,minSize:18,closed:null},
  {id:31,name:'쏨뱅이',seasons:[5,6,7,8,9,10],baits:['새우','갯지렁이','에기'],depth:'10-40m',habitat:'암초',avgSize:28,minSize:18,closed:null},
  {id:32,name:'노래미',seasons:[4,5,6,7,8,9,10,11],baits:['새우','갯지렁이','에기'],depth:'3-20m',habitat:'갯바위',avgSize:25,minSize:15,closed:null},
  {id:33,name:'배스',seasons:[4,5,6,7,8,9,10,11],baits:['워커','미노우','지그헤드','크릴'],depth:'2-10m',habitat:'내만',avgSize:35,minSize:20,closed:null},
  {id:34,name:'붕어',seasons:[4,5,6,7,8,9,10],baits:['떡밥','옥수수','지렁이'],depth:'2-8m',habitat:'내만',avgSize:20,minSize:10,closed:null},
  {id:35,name:'잉어',seasons:[5,6,7,8,9],baits:['떡밥','옥수수','지렁이'],depth:'2-10m',habitat:'내만',avgSize:40,minSize:20,closed:null},
  {id:36,name:'메기',seasons:[5,6,7,8,9,10],baits:['지렁이','새우','내장'],depth:'3-12m',habitat:'내만',avgSize:40,minSize:20,closed:null},
  {id:37,name:'가물치',seasons:[5,6,7,8,9],baits:['개구리','미노우','워커'],depth:'2-8m',habitat:'내만',avgSize:45,minSize:25,closed:null},
  {id:38,name:'쭈꾸미',seasons:[3,4,5,6,7,8,9,10],baits:['에기','갯지렁이','새우'],depth:'5-20m',habitat:'암초',avgSize:12,minSize:6,closed:null},
  {id:39,name:'홍어',seasons:[11,12,1,2,3,4],baits:['새우','오징어','멸치'],depth:'30-100m',habitat:'모래',avgSize:60,minSize:40,closed:null},
  {id:40,name:'아귀',seasons:[11,12,1,2,3,4,5],baits:['오징어','멸치','새우'],depth:'50-200m',habitat:'모래',avgSize:50,minSize:30,closed:null},
  {id:41,name:'대구',seasons:[11,12,1,2,3],baits:['멸치','오징어','지그헤드'],depth:'50-200m',habitat:'모래',avgSize:55,minSize:35,closed:null},
  {id:42,name:'명태',seasons:[11,12,1,2,3,4],baits:['멸치','크릴','지그헤드'],depth:'50-200m',habitat:'외해',avgSize:45,minSize:25,closed:null},
  {id:43,name:'임연수어',seasons:[5,6,7,8,9],baits:['새우','갯지렁이','크릴'],depth:'20-60m',habitat:'암초',avgSize:30,minSize:18,closed:null},
  {id:44,name:'옥돔',seasons:[5,6,7,8,9,10],baits:['새우','갯지렁이','오징어'],depth:'30-100m',habitat:'암초',avgSize:35,minSize:22,closed:null},
  {id:45,name:'자리돔',seasons:[5,6,7,8,9],baits:['새우','갯지렁이','크릴'],depth:'5-20m',habitat:'갯바위',avgSize:20,minSize:12,closed:null},
  {id:46,name:'흑돔',seasons:[5,6,7,8,9,10],baits:['새우','갯지렁이','오징어'],depth:'10-40m',habitat:'암초',avgSize:32,minSize:20,closed:null},
  {id:47,name:'청어',seasons:[4,5,6,7,8,9,10],baits:['크릴','멸치','작은지그'],depth:'10-50m',habitat:'외해',avgSize:28,minSize:15,closed:null},
  {id:48,name:'정어리',seasons:[5,6,7,8,9],baits:['크릴','작은바늘'],depth:'10-40m',habitat:'외해',avgSize:18,minSize:10,closed:null},
  {id:49,name:'황새치',seasons:[6,7,8,9],baits:['오징어','멸치','대형지그'],depth:'100-500m',habitat:'외해',avgSize:200,minSize:100,closed:null},
  {id:50,name:'돛새치',seasons:[6,7,8,9],baits:['오징어','멸치','대형지그'],depth:'50-300m',habitat:'외해',avgSize:180,minSize:80,closed:null},
  {id:51,name:'참다랑어',seasons:[6,7,8,9,10],baits:['멸치','오징어','대형지그'],depth:'30-200m',habitat:'외해',avgSize:150,minSize:70,closed:null},
  {id:52,name:'가다랑어',seasons:[6,7,8,9,10],baits:['멸치','크릴','지그헤드'],depth:'20-80m',habitat:'외해',avgSize:50,minSize:30,closed:null},
  {id:53,name:'연어',seasons:[3,4,5,9,10,11],baits:['크릴','작은지그','미노우'],depth:'10-40m',habitat:'외해',avgSize:55,minSize:35,closed:null},
  {id:54,name:'송어',seasons:[3,4,5,9,10,11],baits:['크릴','작은지그','미노우'],depth:'5-20m',habitat:'내만',avgSize:35,minSize:20,closed:null},
  {id:55,name:'산천어',seasons:[1,2,3,4,11,12],baits:['크릴','작은지그','미노우'],depth:'3-15m',habitat:'내만',avgSize:30,minSize:18,closed:null},
  {id:56,name:'빙어',seasons:[12,1,2,3],baits:['크릴','작은바늘','지렁이'],depth:'3-10m',habitat:'내만',avgSize:12,minSize:6,closed:null},
  {id:57,name:'망둑어',seasons:[5,6,7,8,9,10,11],baits:['갯지렁이','새우','크릴'],depth:'1-5m',habitat:'갯벌',avgSize:15,minSize:8,closed:null},
  {id:58,name:'전복',seasons:[5,6,7,8,9,10],baits:['해조류','미역'],depth:'3-20m',habitat:'암초',avgSize:12,minSize:8,closed:null},
  {id:59,name:'해삼',seasons:[4,5,6,7,8,9,10,11],baits:['해조류'],depth:'5-30m',habitat:'모래',avgSize:20,minSize:10,closed:null},
  {id:60,name:'도미(기타)',seasons:[4,5,6,7,8,9,10],baits:['새우','갯지렁이','크릴'],depth:'10-40m',habitat:'암초',avgSize:30,minSize:18,closed:null}
];
""")
    
    # ===== FISHING POINTS =====
    lines.append("""
// ===== FISHING POINTS (14 Korean locations) =====
const FISHING_POINTS = [
  {id:'p1',name:'부산 광안리',lat:35.1532,lng:129.1188,region:'부산',species:['광어','우럭','농어','참돔','고등어'],port:'광안리해수욕장'},
  {id:'p2',name:'인천 소래포구',lat:37.3986,lng:126.7412,region:'인천',species:['숭어','농어','망둑어','전어','우럭'],port:'소래포구'},
  {id:'p3',name:'강원도 양양',lat:38.0841,lng:128.6282,region:'강원',species:['광어','우럭','볼락','쥐치','고등어'],port:'양양항'},
  {id:'p4',name:'충남 태안',lat:36.7453,lng:126.2977,region:'충남',species:['우럭','농어','감성돔','도다리','주꾸미'],port:'태안항'},
  {id:'p5',name:'전남 여수',lat:34.7604,lng:127.6622,region:'전남',species:['참돔','감성돔','우럭','농어','문어'],port:'여수항'},
  {id:'p6',name:'경남 통영',lat:34.8453,lng:128.4358,region:'경남',species:['우럭','광어','참돔','감성돔','벵에돔'],port:'통영항'},
  {id:'p7',name:'제주 서귀포',lat:33.2533,lng:126.5618,region:'제주',species:['참돔','벵에돔','돌돔','옥돔','자리돔'],port:'서귀포항'},
  {id:'p8',name:'경북 포항',lat:36.019,lng:129.3713,region:'경북',species:['우럭','광어','고등어','삼치','볼락'],port:'포항항'},
  {id:'p9',name:'전북 군산',lat:35.9714,lng:126.7380,region:'전북',species:['숭어','농어','전어','망둑어','감성돔'],port:'군산항'},
  {id:'p10',name:'경기 안산 방아머리',lat:37.3311,lng:126.7101,region:'경기',species:['농어','우럭','숭어','망둑어','전어'],port:'방아머리'},
  {id:'p11',name:'강원 속초',lat:38.207,lng:128.5969,region:'강원',species:['광어','우럭','볼락','삼치','고등어'],port:'속초항'},
  {id:'p12',name:'충남 보령 대천',lat:36.4917,lng:126.5617,region:'충남',species:['농어','우럭','감성돔','주꾸미','도다리'],port:'대천항'},
  {id:'p13',name:'전남 완도',lat:34.371,lng:126.7293,region:'전남',species:['참돔','감성돔','우럭','문어','전복'],port:'완도항'},
  {id:'p14',name:'제주 제주시',lat:33.4996,lng:126.5313,region:'제주',species:['참돔','벵에돔','돌돔','옥돔','고등어'],port:'제주항'}
];

// ===== DATA HELPERS =====
function getCatches() { return JSON.parse(localStorage.getItem('fc_catches') || '[]'); }
function setCatches(d) { localStorage.setItem('fc_catches', JSON.stringify(d)); }
function getSettings() { return JSON.parse(localStorage.getItem('fc_settings') || '{"darkMode":true}'); }
function setSettings(s) { localStorage.setItem('fc_settings', JSON.stringify(s)); }

function getSpeciesName(id) { const s = SPECIES_DB.find(x=>x.id==id); return s?s.name:'알 수 없음'; }

// ===== TAB SYSTEM =====
function switchTab(tab) {
  document.querySelectorAll('.nav-item').forEach(n=>n.classList.toggle('active',n.dataset.tab===tab));
  document.querySelectorAll('.page').forEach(p=>{
    p.classList.remove('active','exit-left');
    if(p.id==='page-'+tab) p.classList.add('active');
  });
  APP.currentTab = tab;
  if(tab==='stats') renderStats();
  if(tab==='gallery') renderGallery();
  if(tab==='record') renderCatchList();
  if(tab==='map') setTimeout(()=>{if(APP.map) APP.map.invalidateSize()},100);
}

function switchToMap() {
  switchTab('map');
}

// ===== DARK MODE =====
function applyTheme(dark) {
  document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
  document.getElementById('darkToggleBtn').textContent = dark ? '🌙' : '☀️';
  const s = getSettings();
  s.darkMode = dark;
  setSettings(s);
}

function toggleDarkMode() {
  const s = getSettings();
  applyTheme(!s.darkMode);
}
""")
    
    # ===== MAP =====
    lines.append("""
// ===== MAP =====
function initMap() {
  if(APP.map) return;
  APP.map = L.map('map', {
    center: [36.5, 127.5],
    zoom: 7,
    zoomControl: false,
    attributionControl: true
  });
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors',
    maxZoom: 18
  }).addTo(APP.map);
  
  L.control.zoom({position:'bottomleft'}).addTo(APP.map);
  
  APP.map.on('click', function(e) {
    APP.selectedLat = e.latlng.lat;
    APP.selectedLng = e.latlng.lng;
    document.getElementById('locationDisplay').value = e.latlng.lat.toFixed(4)+', '+e.latlng.lng.toFixed(4);
    if(APP.currentTab==='record') switchTab('record');
  });
  
  renderMapMarkers();
}

function renderMapMarkers() {
  if(!APP.map) return;
  // Clear old markers
  if(APP.markers.length) {
    APP.markers.forEach(m=>APP.map.removeLayer(m));
    APP.markers = [];
  }
  
  const catches = getCatches();
  
  FISHING_POINTS.forEach((pt, idx) => {
    // Compute crowd level from recent catches at/near this point
    const nearbyCatches = catches.filter(c => {
      const d = dist(c.lat, c.lng, pt.lat, pt.lng);
      return d < 0.5;
    });
    const avgCrowd = nearbyCatches.length ? nearbyCatches.reduce((s,c)=>s+(c.crowd||3),0)/nearbyCatches.length : 0;
    const crowdEmoji = avgCrowd <= 2 ? '🟢' : avgCrowd <= 3.5 ? '🟡' : '🔴';
    const crowdLabel = avgCrowd <= 2 ? '여유' : avgCrowd <= 3.5 ? '보통' : '붐빔';
    
    // Compute recommendation score
    const tide = getTideInfo();
    const now = new Date();
    const month = now.getMonth()+1;
    const hour = now.getHours();
    const score = computePointScore(pt, tide, month, hour, nearbyCatches.length, avgCrowd);
    
    const marker = L.marker([pt.lat, pt.lng], {
      icon: L.divIcon({
        html: `<div style="background:var(--accent);color:#fff;border-radius:50%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:700;box-shadow:0 2px 6px rgba(0,0,0,.4);border:2px solid ${score>70?'#22C55E':'#F59E0B'}">${crowdEmoji}</div>`,
        className: '',
        iconSize: [36,36],
        iconAnchor: [18,18]
      })
    }).addTo(APP.map);
    
    marker.bindTooltip(pt.name+' ('+crowdLabel+')', {direction:'top',offset:[0,-18]});
    
    marker.on('click', function() {
      showPointDetail(pt, nearbyCatches, avgCrowd, score, tide);
    });
    
    APP.markers.push(marker);
  });
  
  // Add catch markers
  catches.forEach(c => {
    if(!c.lat||!c.lng) return;
    const m = L.circleMarker([c.lat, c.lng], {
      radius: 6,
      color: '#0D9488',
      fillColor: '#0D9488',
      fillOpacity: 0.7,
      weight: 2
    }).addTo(APP.map);
    const sname = getSpeciesName(c.species);
    m.bindTooltip(sname+' ('+c.date+')', {direction:'top'});
    m.on('click', function() {
      showCatchDetail(c);
    });
    APP.markers.push(m);
  });
}

function dist(lat1,lng1,lat2,lng2) {
  const R = 6371;
  const dLat = (lat2-lat1)*Math.PI/180;
  const dLng = (lng2-lng1)*Math.PI/180;
  const a = Math.sin(dLat/2)**2 + Math.cos(lat1*Math.PI/180)*Math.cos(lat2*Math.PI/180)*Math.sin(dLng/2)**2;
  return R*2*Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}

function locateMe() {
  if(!navigator.geolocation) {
    showAlert('🚫','GPS를 지원하지 않는 브라우저입니다');
    return;
  }
  navigator.geolocation.getCurrentPosition(
    pos => {
      const {latitude,longitude} = pos.coords;
      APP.map.setView([latitude,longitude], 13);
      L.circleMarker([latitude,longitude], {
        radius: 8,
        color: '#0284C7',
        fillColor: '#38BDF8',
        fillOpacity: 0.8,
        weight: 3
      }).addTo(APP.map);
      APP.selectedLat = latitude;
      APP.selectedLng = longitude;
      document.getElementById('locationDisplay').value = latitude.toFixed(4)+', '+longitude.toFixed(4);
    },
    err => {
      let msg = '위치를 가져올 수 없습니다';
      if(err.code===1) msg = '위치 접근 권한이 거부되었습니다';
      else if(err.code===2) msg = 'GPS 신호를 찾을 수 없습니다';
      showAlert('📍', msg);
    },
    {enableHighAccuracy:true,timeout:10000}
  );
}
""")
    
    # ===== POINT DETAIL & RECOMMENDATION =====
    lines.append("""
// ===== POINT DETAIL & RECOMMENDATIONS =====
function computePointScore(pt, tide, month, hour, recentCount, avgCrowd) {
  let score = 50;
  // Season match
  const inSeasonSpecies = pt.species.filter(name => {
    const s = SPECIES_DB.find(x=>x.name===name);
    return s && s.seasons.includes(month);
  });
  score += inSeasonSpecies.length * 8;
  
  // Tide match
  if(tide.phase==='만조'||tide.phase==='간조') score += 10;
  else score += 5;
  
  // Time of day (dawn/evening bonus)
  if(hour>=5&&hour<=7) score += 10;
  else if(hour>=17&&hour<=20) score += 8;
  else if(hour>=8&&hour<=16) score += 5;
  else score += 3;
  
  // Recent activity
  score += Math.min(recentCount * 3, 15);
  
  // Crowd (lower = better for weekend, higher = better for weekday)
  const day = new Date().getDay();
  if(day===0||day===6) {
    score += Math.max(0, 10 - avgCrowd * 2);
  } else {
    score += avgCrowd >= 2 ? 5 : 0;
  }
  
  return Math.min(Math.max(Math.round(score), 0), 100);
}

function showPointDetail(pt, nearbyCatches, avgCrowd, score, tide) {
  const month = new Date().getMonth()+1;
  const inSeason = pt.species.filter(name => {
    const s = SPECIES_DB.find(x=>x.name===name);
    return s && s.seasons.includes(month);
  });
  
  document.getElementById('bsTitle').textContent = '🎯 '+pt.name;
  
  let html = `
    <div style="margin-bottom:12px">
      <span class="tag">${pt.region}</span>
      <span class="tag tag-teal">${pt.port}</span>
      <span class="tag">추천점수: ${score}점</span>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-size:13px;font-weight:600;color:var(--text-secondary);margin-bottom:4px">🌊 현재 물때</div>
      <div style="font-size:16px;font-weight:700">${tide.phase} (${tide.level})</div>
      <div style="font-size:13px;color:var(--text-muted)">다음 ${tide.nextPhase}: ${tide.nextTime}</div>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-size:13px;font-weight:600;color:var(--text-secondary);margin-bottom:4px">🐟 현재 계절 어종 (${inSeason.length}종)</div>
      <div style="display:flex;flex-wrap:wrap;gap:4px">${inSeason.map(n=>'<span class="tag tag-teal">'+n+'</span>').join('')}</div>
    </div>
  `;
  
  if(nearbyCatches.length > 0) {
    html += `
    <div style="margin-bottom:12px">
      <div style="font-size:13px;font-weight:600;color:var(--text-secondary);margin-bottom:4px">📋 최근 조행 (${nearbyCatches.length}건)</div>
      ${nearbyCatches.slice(-5).reverse().map(c => {
        const sname = getSpeciesName(c.species);
        return '<div style="font-size:13px;padding:4px 0;border-bottom:1px solid var(--border);display:flex;justify-content:space-between">'+
          '<span>'+sname+'</span><span style="color:var(--text-muted)">'+c.date+' '+(c.size||'')+'cm</span></div>';
      }).join('')}
    </div>`;
  }
  
  const crowdEmoji = avgCrowd <= 2 ? '🟢' : avgCrowd <= 3.5 ? '🟡' : '🔴';
  const crowdLabel = avgCrowd <= 2 ? '여유' : avgCrowd <= 3.5 ? '보통' : '붐빔';
  html += `
    <div style="margin-bottom:12px">
      <div style="font-size:13px;font-weight:600;color:var(--text-secondary);margin-bottom:4px">👥 혼잡도</div>
      <div style="display:flex;align-items:center;gap:8px">
        <span style="font-size:20px">${crowdEmoji}</span>
        <span>${crowdLabel} ${avgCrowd > 0 ? '(평균 '+avgCrowd.toFixed(1)+'/5)' : '(데이터 없음)'}</span>
      </div>
    </div>
  `;
  
  if(score > 70) {
    const topSpecies = inSeason.length > 0 ? inSeason.slice(0,2).join('/') : pt.species.slice(0,2).join('/');
    html += `<div class="insight-card"><div class="ic-label">💡 추천</div><div class="ic-value">이 포인트 추천: 오늘 물때와 계절에 적합한 ${topSpecies}가 많습니다</div></div>`;
  }
  
  document.getElementById('bsContent').innerHTML = html;
  showBottomSheet();
}

function showCatchDetail(c) {
  const sname = getSpeciesName(c.species);
  const tidePhase = c.tide ? c.tide.phase || c.tide : '정보없음';
  document.getElementById('bsTitle').textContent = '🐟 '+sname;
  
  let html = `
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px">
      <div class="card" style="margin:0;padding:10px;text-align:center">
        <div style="font-size:11px;color:var(--text-muted)">📏 크기</div>
        <div style="font-size:16px;font-weight:700">${c.size||'-'} cm</div>
      </div>
      <div class="card" style="margin:0;padding:10px;text-align:center">
        <div style="font-size:11px;color:var(--text-muted)">⚖️ 무게</div>
        <div style="font-size:16px;font-weight:700">${c.weight||'-'} kg</div>
      </div>
      <div class="card" style="margin:0;padding:10px;text-align:center">
        <div style="font-size:11px;color:var(--text-muted)">🌤️ 날씨</div>
        <div style="font-size:16px;font-weight:700">${c.weather||'-'}</div>
      </div>
      <div class="card" style="margin:0;padding:10px;text-align:center">
        <div style="font-size:11px;color:var(--text-muted)">🌊 물때</div>
        <div style="font-size:16px;font-weight:700">${tidePhase}</div>
      </div>
    </div>
    <div style="margin-bottom:8px"><span style="font-size:13px;color:var(--text-secondary)">🪱 미끼:</span> ${c.bait||'-'}</div>
    <div style="margin-bottom:8px"><span style="font-size:13px;color:var(--text-secondary)">👥 혼잡도:</span> ${'⭐'.repeat(Math.round(c.crowd||0))||'-'}</div>
    <div style="margin-bottom:8px"><span style="font-size:13px;color:var(--text-secondary)">📅 날짜:</span> ${c.date} ${c.time||''}</div>
    <div style="margin-bottom:8px"><span style="font-size:13px;color:var(--text-secondary)">📍 위치:</span> ${c.lat&&c.lng?c.lat.toFixed(4)+', '+c.lng.toFixed(4):'-'}</div>
    ${c.notes?'<div style="font-size:13px;color:var(--text-muted)">📝 '+c.notes+'</div>':''}
  `;
  
  document.getElementById('bsContent').innerHTML = html;
  showBottomSheet();
}

function showBottomSheet() {
  document.getElementById('bsOverlay').classList.add('show');
  document.getElementById('bottomSheet').classList.add('show');
}

function hideBottomSheet() {
  document.getElementById('bsOverlay').classList.remove('show');
  document.getElementById('bottomSheet').classList.remove('show');
}
""")
    
    # ===== PHOTO =====
    lines.append("""
// ===== PHOTO UPLOAD =====
async function handlePhotoUpload(e) {
  const file = e.target.files[0];
  if(!file) return;
  
  document.getElementById('uploadText').textContent = '⏳ EXIF 분석 중...';
  document.getElementById('uploadIcon').style.display = 'none';
  
  try {
    // Read as base64 for preview
    const reader = new FileReader();
    reader.onload = function(ev) {
      const preview = document.getElementById('photoPreview');
      preview.src = ev.target.result;
      preview.style.display = 'block';
      APP.photoData = ev.target.result;
      document.getElementById('uploadText').innerHTML = '✅ 사진 업로드 완료<br><small>다시 선택하려면 클릭</small>';
    };
    reader.readAsDataURL(file);
    
    // Extract EXIF
    try {
      const exifData = await exifr.parse(file, {tiff:true,exif:true,gps:true});
      if(exifData) {
        if(exifData.DateTimeOriginal) {
          const dt = new Date(exifData.DateTimeOriginal);
          APP.photoTime = dt.toISOString();
          document.getElementById('uploadText').innerHTML += '<br><small>📸 촬영: '+dt.toLocaleString('ko-KR')+'</small>';
        }
        if(exifData.latitude && exifData.longitude) {
          APP.selectedLat = exifData.latitude;
          APP.selectedLng = exifData.longitude;
          document.getElementById('locationDisplay').value = exifData.latitude.toFixed(4)+', '+exifData.longitude.toFixed(4);
          document.getElementById('uploadText').innerHTML += '<br><small>📍 GPS: 자동 추출됨</small>';
        }
      }
    } catch(exifErr) {
      document.getElementById('uploadText').innerHTML += '<br><small>⚠️ EXIF 정보 없음 (시간/수동 입력 필요)</small>';
    }
    
    document.getElementById('photoUpload').classList.add('has-photo');
  } catch(err) {
    document.getElementById('uploadText').textContent = '❌ 파일 읽기 실패';
    console.error('Photo error:', err);
  }
}
""")
    
    # ===== SPECIES SEARCH =====
    lines.append("""
// ===== SPECIES SEARCH =====
function searchSpecies(query) {
  const results = document.getElementById('speciesResults');
  if(!query || query.length < 1) {
    // Show all species if query is short
    const all = SPECIES_DB.slice(0,15);
    results.innerHTML = all.map(s => 
      '<div class="ac-item" onclick="selectSpecies('+s.id+')">'+
        '<span>'+s.name+'</span>'+
        '<span class="ac-habitat">'+s.habitat+' | '+s.avgSize+'cm</span>'+
      '</div>'
    ).join('');
    results.classList.add('show');
    return;
  }
  
  const q = query.toLowerCase();
  const matches = SPECIES_DB.filter(s => s.name.includes(q)).slice(0,15);
  
  if(matches.length === 0) {
    results.innerHTML = '<div class="ac-item" style="color:var(--text-muted);justify-content:center">검색 결과 없음</div>';
    results.classList.add('show');
    return;
  }
  
  results.innerHTML = matches.map(s => 
    '<div class="ac-item" onclick="selectSpecies('+s.id+')">'+
      '<span>'+s.name+'</span>'+
      '<span class="ac-habitat">'+s.habitat+' | 평균 '+s.avgSize+'cm</span>'+
    '</div>'
  ).join('');
  results.classList.add('show');
}

function selectSpecies(id) {
  const s = SPECIES_DB.find(x=>x.id===id);
  if(!s) return;
  APP.selectedSpecies = id;
  document.getElementById('speciesInput').value = s.name;
  document.getElementById('speciesResults').classList.remove('show');
}

// Close species results on click outside
document.addEventListener('click', function(e) {
  if(!e.target.closest('.autocomplete-wrap')) {
    document.getElementById('speciesResults').classList.remove('show');
  }
});
""")
    
    # ===== CROWD =====
    lines.append("""
// ===== CROWD SELECTOR =====
function setCrowd(level) {
  APP.selectedCrowd = level;
  document.querySelectorAll('.crowd-btn').forEach((btn,i)=>{
    const lvl = parseInt(btn.dataset.level);
    if(lvl <= level) {
      const colors = ['','#22C55E','#4ADE80','#F59E0B','#FB923C','#EF4444'];
      btn.style.background = colors[lvl];
      btn.style.color = '#fff';
    } else {
      btn.style.background = 'var(--bg-surface)';
      btn.style.color = 'var(--text-primary)';
    }
  });
}
""")
    
    # ===== TIDE =====
    lines.append("""
// ===== TIDE CALCULATOR =====
function getTideInfo(date) {
  date = date || new Date();
  
  // Approximate lunar age (days since new moon)
  const knownNewMoon = new Date(2024, 0, 11); // Approximate
  const diffDays = (date - knownNewMoon) / (1000*60*60*24);
  const lunarAge = ((diffDays % 29.53) + 29.53) % 29.53;
  
  // Spring tide ~new/full moon; neap tide ~quarter moons
  const tideRange = 0.5 + 0.5 * Math.cos(lunarAge / 29.53 * 2 * Math.PI);
  
  // Current hour angle effect
  const hours = date.getHours() + date.getMinutes()/60;
  const dailyPhase = (hours / 24) * 2 * Math.PI;
  
  // Tide level: combine lunar age (spring/neap) and daily cycle
  const level = Math.sin(dailyPhase) * tideRange;
  
  // Determine phase
  let phase, nextPhase;
  const absLevel = Math.abs(level);
  const trend = Math.cos(dailyPhase); // positive = rising, negative = falling
  
  if(absLevel > 0.7) {
    phase = level > 0 ? '만조' : '간조';
    nextPhase = level > 0 ? '간조' : '만조';
  } else if(trend > 0) {
    phase = level > 0 ? '썰물' : '밀물';
    nextPhase = '만조';
  } else {
    phase = level > 0 ? '썰물' : '밀물';
    nextPhase = '간조';
  }
  
  // Estimate next change time
  const nextChangeHours = (Math.PI/2 - Math.abs(Math.asin(Math.sin(dailyPhase)))) / (2*Math.PI) * 24;
  const nextDate = new Date(date.getTime() + nextChangeHours * 60 * 60 * 1000);
  const nextTime = nextDate.getHours().toString().padStart(2,'0')+':'+nextDate.getMinutes().toString().padStart(2,'0');
  
  const levelPercent = Math.round(Math.abs(level) * 100);
  
  return {
    phase: phase,
    nextPhase: nextPhase,
    nextTime: nextTime,
    level: levelPercent+'%',
    rawLevel: level,
    lunarAge: Math.round(lunarAge)
  };
}

function getTidePhaseName() {
  const t = getTideInfo();
  return t.phase;
}
""")
    
    # ===== SAVE CATCH =====
    lines.append("""
// ===== SAVE CATCH =====
function saveCatch() {
  const species = APP.selectedSpecies;
  if(!species) {
    showAlert('🐟','어종을 선택해주세요');
    return;
  }
  
  const now = new Date();
  let catchDate, catchTime;
  
  // Use photo EXIF time if available, otherwise use current time
  if(APP.photoTime) {
    const dt = new Date(APP.photoTime);
    catchDate = dt.toISOString().split('T')[0];
    catchTime = dt.getHours().toString().padStart(2,'0')+':'+dt.getMinutes().toString().padStart(2,'0');
  } else {
    catchDate = now.toISOString().split('T')[0];
    catchTime = now.getHours().toString().padStart(2,'0')+':'+now.getMinutes().toString().padStart(2,'0');
  }
  
  const tideInfo = getTideInfo(new Date(catchDate+'T'+catchTime));
  
  const catchRecord = {
    id: Date.now() + '_' + Math.random().toString(36).substr(2,4),
    species: species,
    date: catchDate,
    time: catchTime,
    lat: APP.selectedLat,
    lng: APP.selectedLng,
    photoBase64: APP.photoData || null,
    photoTime: APP.photoTime || null,
    size: parseFloat(document.getElementById('sizeInput').value) || null,
    weight: parseFloat(document.getElementById('weightInput').value) || null,
    bait: document.getElementById('baitInput').value || null,
    crowd: APP.selectedCrowd,
    weather: document.getElementById('weatherInput').value,
    tide: tideInfo.phase,
    notes: document.getElementById('notesInput').value || null,
    timeOfDay: getTimeOfDay(catchTime)
  };
  
  const catches = getCatches();
  catches.unshift(catchRecord);
  setCatches(catches);
  
  // Reset form
  resetForm();
  
  showAlert('🎣','기록이 저장되었습니다!');
  renderCatchList();
  renderMapMarkers();
  updateGalleryBadge();
}

function getTimeOfDay(timeStr) {
  const h = parseInt(timeStr);
  if(h >= 0 && h < 5) return '새벽';
  if(h >= 5 && h < 8) return '아침';
  if(h >= 8 && h < 12) return '오전';
  if(h >= 12 && h < 17) return '오후';
  if(h >= 17 && h < 20) return '저녁';
  return '밤';
}

function resetForm() {
  APP.selectedSpecies = null;
  APP.photoData = null;
  APP.photoTime = null;
  APP.selectedLat = null;
  APP.selectedLng = null;
  APP.selectedCrowd = 3;
  
  document.getElementById('speciesInput').value = '';
  document.getElementById('sizeInput').value = '';
  document.getElementById('weightInput').value = '';
  document.getElementById('baitInput').value = '';
  document.getElementById('weatherInput').value = '맑음';
  document.getElementById('notesInput').value = '';
  document.getElementById('locationDisplay').value = '';
  document.getElementById('photoPreview').style.display = 'none';
  document.getElementById('photoPreview').src = '';
  document.getElementById('uploadIcon').style.display = 'block';
  document.getElementById('uploadText').innerHTML = '사진을 선택하세요<br><small>촬영 시간 & GPS 자동 추출</small>';
  document.getElementById('photoUpload').classList.remove('has-photo');
  document.getElementById('photoInput').value = '';
  setCrowd(3);
}

function getLocation() {
  if(!navigator.geolocation) {
    showAlert('🚫','GPS를 지원하지 않습니다');
    return;
  }
  navigator.geolocation.getCurrentPosition(
    pos => {
      APP.selectedLat = pos.coords.latitude;
      APP.selectedLng = pos.coords.longitude;
      document.getElementById('locationDisplay').value = pos.coords.latitude.toFixed(4)+', '+pos.coords.longitude.toFixed(4);
    },
    err => showAlert('📍','위치를 가져올 수 없습니다: '+(err.code===1?'권한 거부':err.code===2?'신호 없음':'오류')),
    {enableHighAccuracy:true,timeout:10000}
  );
}
""")
    
    # ===== CATCH LIST =====
    lines.append("""
// ===== CATCH LIST =====
function renderCatchList() {
  const catches = getCatches();
  const container = document.getElementById('catchList');
  
  if(catches.length === 0) {
    container.innerHTML = '<div class="empty-state"><div class="es-icon">🎣</div><div class="es-text">아직 기록이 없습니다</div><div style="font-size:13px;color:var(--text-muted)">첫 낚시 기록을 남겨보세요!</div></div>';
    return;
  }
  
  container.innerHTML = catches.slice(0,20).map(c => {
    const sname = getSpeciesName(c.species);
    const tideEmoji = c.tide==='만조'?'🌊':c.tide==='간조'?'🏖️':c.tide==='밀물'?'⬆️':c.tide==='썰물'?'⬇️':'🌊';
    return '<div class="catch-card" onclick="showCatchDetail('+JSON.stringify(c).replace(/"/g,'&quot;')+')">'+
      '<div class="catch-thumb">'+(c.photoBase64?'<img src="'+c.photoBase64+'" alt="">':'🐟')+'</div>'+
      '<div class="catch-info">'+
        '<div class="ci-species">'+sname+'</div>'+
        '<div class="ci-meta">'+
          '<span>📅 '+c.date+'</span>'+
          '<span>⏰ '+c.time+'</span>'+
          (c.size?'<span>📏 '+c.size+'cm</span>':'')+
          '<span>'+tideEmoji+' '+c.tide+'</span>'+
          (c.weather?'<span>'+c.weather+'</span>':'')+
        '</div>'+
      '</div>'+
    '</div>';
  }).join('');
}
""")
    
    # ===== STATS =====
    lines.append("""
// ===== STATS =====
function renderStats() {
  const container = document.getElementById('statsContent');
  const catches = getCatches();
  
  if(catches.length === 0) {
    container.innerHTML = '<div class="empty-state"><div class="es-icon">📊</div><div class="es-text">통계를 표시할 데이터가 없습니다</div><div style="font-size:13px;color:var(--text-muted)">낚시 기록을 추가해주세요</div></div>';
    return;
  }
  
  // Summary stats
  const totalCatches = catches.length;
  const uniqueSpecies = [...new Set(catches.map(c=>c.species))].length;
  const tidePhases = catches.map(c=>c.tide).filter(Boolean);
  const bestTide = getMostCommon(tidePhases);
  const timeSlots = catches.map(c=>c.timeOfDay||getTimeOfDay(c.time));
  const bestTime = getMostCommon(timeSlots);
  
  let html = `
    <div class="stats-grid">
      <div class="stat-card"><div class="sc-icon">🎣</div><div class="sc-value">${totalCatches}</div><div class="sc-label">총 조행</div></div>
      <div class="stat-card"><div class="sc-icon">🐟</div><div class="sc-value">${uniqueSpecies}</div><div class="sc-label">어종 수</div></div>
      <div class="stat-card"><div class="sc-icon">🌊</div><div class="sc-value">${bestTide||'-'}</div><div class="sc-label">최고 물때</div></div>
      <div class="stat-card"><div class="sc-icon">⏰</div><div class="sc-value">${bestTime||'-'}</div><div class="sc-label">최고 시간</div></div>
    </div>
    <div class="insight-card"><div class="ic-label">💡 인사이트</div><div class="ic-value">가장 많이 잡은 시간대: ${bestTime} | 가장 좋은 물때: ${bestTide}</div></div>
  `;
  
  // Chart: Species distribution (doughnut)
  html += '<div class="chart-wrap"><h3>🐟 어종 분포</h3><canvas class="chart-canvas" id="chartSpecies"></canvas></div>';
  
  // Chart: Time of day (bar)
  html += '<div class="chart-wrap"><h3>⏰ 시간대별 성공</h3><canvas class="chart-canvas" id="chartTimeOfDay"></canvas></div>';
  
  // Chart: Tide success (bar)
  html += '<div class="chart-wrap"><h3>🌊 물때별 성공</h3><canvas class="chart-canvas" id="chartTide"></canvas></div>';
  
  // Chart: Monthly trend (line)
  html += '<div class="chart-wrap"><h3>📅 월별 추이</h3><canvas class="chart-canvas" id="chartMonthly"></canvas></div>';
  
  // Chart: Weather success (bar)
  html += '<div class="chart-wrap"><h3>🌤️ 날씨별 성공</h3><canvas class="chart-canvas" id="chartWeather"></canvas></div>';
  
  // Heatmap (24h x 7d)
  html += '<div class="chart-wrap"><h3>🔥 시간×요일 히트맵</h3><div id="heatmapContainer" style="overflow-x:auto"></div></div>';
  
  container.innerHTML = html;
  
  // Build charts after DOM update
  setTimeout(() => {
    buildSpeciesChart(catches);
    buildTimeOfDayChart(catches);
    buildTideChart(catches);
    buildMonthlyChart(catches);
    buildWeatherChart(catches);
    buildHeatmap(catches);
  }, 50);
}

function getMostCommon(arr) {
  if(!arr.length) return null;
  const freq = {};
  arr.forEach(v => freq[v] = (freq[v]||0)+1);
  return Object.entries(freq).sort((a,b)=>b[1]-a[1])[0][0];
}

function buildSpeciesChart(catches) {
  const el = document.getElementById('chartSpecies');
  if(!el) return;
  const groups = {};
  catches.forEach(c => {
    const n = getSpeciesName(c.species);
    groups[n] = (groups[n]||0)+1;
  });
  const sorted = Object.entries(groups).sort((a,b)=>b[1]-a[1]);
  destroyChart('chartSpecies');
  APP.charts.chartSpecies = new Chart(el, {
    type: 'doughnut',
    data: {
      labels: sorted.map(s=>s[0]),
      datasets: [{
        data: sorted.map(s=>s[1]),
        backgroundColor: ['#0284C7','#0D9488','#F59E0B','#EF4444','#8B5CF6','#EC4899','#14B8A6','#F97316','#06B6D4','#84CC16'],
        borderWidth: 0
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {legend:{position:'bottom',labels:{color:'var(--text-secondary)',boxWidth:12,font:{size:11}}}}
    }
  });
}

function buildTimeOfDayChart(catches) {
  const el = document.getElementById('chartTimeOfDay');
  if(!el) return;
  const slots = ['새벽','아침','오전','오후','저녁','밤'];
  const counts = slots.map(s => catches.filter(c=>(c.timeOfDay||getTimeOfDay(c.time))===s).length);
  destroyChart('chartTimeOfDay');
  APP.charts.chartTimeOfDay = new Chart(el, {
    type: 'bar',
    data: {
      labels: slots,
      datasets: [{label:'성공 횟수',data:counts,backgroundColor:'#0284C7',borderRadius:4}]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      scales: {y:{beginAtZero:true,grid:{color:'var(--border)'},ticks:{color:'var(--text-muted)'}},x:{grid:{display:false},ticks:{color:'var(--text-secondary)'}}},
      plugins: {legend:{display:false}}
    }
  });
}

function buildTideChart(catches) {
  const el = document.getElementById('chartTide');
  if(!el) return;
  const phases = ['간조','썰물','밀물','만조'];
  const counts = phases.map(p => catches.filter(c=>c.tide===p).length);
  const colors = ['#0D9488','#0284C7','#38BDF8','#2DD4BF'];
  destroyChart('chartTide');
  APP.charts.chartTide = new Chart(el, {
    type: 'bar',
    data: {
      labels: phases,
      datasets: [{label:'성공 횟수',data:counts,backgroundColor:colors,borderRadius:4}]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      scales: {y:{beginAtZero:true,grid:{color:'var(--border)'},ticks:{color:'var(--text-muted)'}},x:{grid:{display:false},ticks:{color:'var(--text-secondary)'}}},
      plugins: {legend:{display:false}}
    }
  });
}

function buildMonthlyChart(catches) {
  const el = document.getElementById('chartMonthly');
  if(!el) return;
  const months = ['1월','2월','3월','4월','5월','6월','7월','8월','9월','10월','11월','12월'];
  const counts = months.map((_,i) => catches.filter(c=>{
    const m = parseInt(c.date.split('-')[1]);
    return m === i+1;
  }).length);
  
  // Build gradient fill
  const gradient = el.getContext('2d').createLinearGradient(0,0,0,200);
  gradient.addColorStop(0,'rgba(2,132,199,.4)');
  gradient.addColorStop(1,'rgba(2,132,199,0)');
  
  destroyChart('chartMonthly');
  APP.charts.chartMonthly = new Chart(el, {
    type: 'line',
    data: {
      labels: months,
      datasets: [{
        label:'조행 수',data:counts,
        borderColor:'#0284C7',backgroundColor:gradient,
        fill:true,tension:.3,
        pointBackgroundColor:'#38BDF8',pointRadius:3
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      scales: {y:{beginAtZero:true,grid:{color:'var(--border)'},ticks:{color:'var(--text-muted)'}},x:{grid:{display:false},ticks:{color:'var(--text-secondary)'}}},
      plugins: {legend:{display:false}}
    }
  });
}

function buildWeatherChart(catches) {
  const el = document.getElementById('chartWeather');
  if(!el) return;
  const weathers = ['맑음','흐림','비','눈'];
  const counts = weathers.map(w => catches.filter(c=>c.weather===w).length);
  const emojis = ['☀️','☁️','🌧️','❄️'];
  destroyChart('chartWeather');
  APP.charts.chartWeather = new Chart(el, {
    type: 'bar',
    data: {
      labels: weathers.map((w,i)=>emojis[i]+' '+w),
      datasets: [{label:'성공 횟수',data:counts,backgroundColor:['#F59E0B','#94A3B8','#3B82F6','#E0F2FE'],borderRadius:4}]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      scales: {y:{beginAtZero:true,grid:{color:'var(--border)'},ticks:{color:'var(--text-muted)'}},x:{grid:{display:false},ticks:{color:'var(--text-secondary)'}}},
      plugins: {legend:{display:false}}
    }
  });
}

function buildHeatmap(catches) {
  const container = document.getElementById('heatmapContainer');
  if(!container) return;
  
  const days = ['일','월','화','수','목','금','토'];
  const hours = Array.from({length:24},(_,i)=>i);
  
  // Build matrix
  const matrix = {};
  hours.forEach(h => { matrix[h] = {}; days.forEach((_,d) => { matrix[h][d] = 0; }); });
  
  catches.forEach(c => {
    if(!c.date||!c.time) return;
    const d = new Date(c.date+'T'+(c.time||'12:00'));
    const day = d.getDay();
    const hour = d.getHours();
    if(matrix[hour] && matrix[hour][day] !== undefined) matrix[hour][day]++;
  });
  
  const maxVal = Math.max(1, ...Object.values(matrix).flatMap(h=>Object.values(h)));
  
  let tableHtml = '<table style="border-collapse:collapse;font-size:11px;width:100%"><tr><td style="padding:2px;color:var(--text-muted)"></td>';
  tableHtml += days.map(d => '<td style="padding:2px;text-align:center;color:var(--text-secondary);font-weight:600">'+d+'</td>').join('');
  tableHtml += '</tr>';
  
  hours.forEach(h => {
    tableHtml += '<tr><td style="padding:2px;color:var(--text-muted);text-align:right;width:30px">'+h+'</td>';
    days.forEach((_,d) => {
      const val = matrix[h][d] || 0;
      const intensity = val / maxVal;
      const r = Math.round(11 + 150 * intensity);
      const g = Math.round(29 + 100 * intensity);
      const b = Math.round(58 + 80 * intensity);
      const bright = intensity > 0.5 ? '#fff' : '#94A3B8';
      tableHtml += '<td style="padding:0"><div style="background:rgb('+r+','+g+','+b+');color:'+bright+';width:100%;aspect-ratio:1;display:flex;align-items:center;justify-content:center;border-radius:2px;font-size:10px;font-weight:'+(val>0?'700':'400')+'">'+(val>0?val:'')+'</div></td>';
    });
    tableHtml += '</tr>';
  });
  
  tableHtml += '</table><div style="font-size:10px;color:var(--text-muted);margin-top:4px">가로: 요일 | 세로: 시간 (진할수록 많이 잡힘)</div>';
  
  container.innerHTML = tableHtml;
}

function destroyChart(id) {
  if(APP.charts[id]) { APP.charts[id].destroy(); delete APP.charts[id]; }
}
""")
    
    # ===== GALLERY =====
    lines.append("""
// ===== GALLERY =====
function renderGallery() {
  const container = document.getElementById('galleryContent');
  const search = (document.getElementById('gallerySearch').value||'').toLowerCase();
  const catches = getCatches();
  
  const withPhotos = catches.filter(c => c.photoBase64 && (!search || getSpeciesName(c.species).includes(search)));
  
  if(withPhotos.length === 0) {
    container.innerHTML = '<div class="empty-state"><div class="es-icon">📷</div><div class="es-text">'+
      (search?'일치하는 사진이 없습니다':'사진이 없습니다')+
      '</div><div style="font-size:13px;color:var(--text-muted)">'+
      (search?'다른 어종으로 검색해보세요':'기록에 사진을 추가하면 여기에 표시됩니다')+
      '</div></div>';
    return;
  }
  
  // Group by date
  const groups = {};
  withPhotos.forEach(c => {
    const d = c.date || '날짜없음';
    if(!groups[d]) groups[d] = [];
    groups[d].push(c);
  });
  
  let html = '';
  Object.entries(groups).sort((a,b)=>b[0].localeCompare(a[0])).forEach(([date, items]) => {
    html += '<div class="gallery-date">📅 '+date+' <span style="font-weight:400;font-size:12px;color:var(--text-muted)">('+items.length+'장)</span></div>';
    html += '<div class="gallery-grid">';
    items.forEach(c => {
      const sname = getSpeciesName(c.species);
      html += '<div class="gallery-item" onclick="openFullscreen(\''+c.photoBase64.replace(/\\/g,'\\\\').replace(/'/g,"\\'")+'\')">'+
        '<img src="'+c.photoBase64+'" alt="'+sname+'" loading="lazy">'+
        '<div class="gi-overlay">'+sname+ (c.size?' '+c.size+'cm':'') +'</div></div>';
    });
    html += '</div>';
  });
  
  container.innerHTML = html;
  updateGalleryBadge();
}

function updateGalleryBadge() {
  const catches = getCatches();
  const count = catches.filter(c=>c.photoBase64).length;
  const badge = document.getElementById('galleryBadge');
  if(count > 0) {
    badge.textContent = count;
    badge.style.display = 'block';
  } else {
    badge.style.display = 'none';
  }
}

function openFullscreen(src) {
  document.getElementById('fsImage').src = src;
  document.getElementById('fsViewer').classList.add('show');
}

function closeFullscreen() {
  document.getElementById('fsViewer').classList.remove('show');
}
""")
    
    # ===== DATA MANAGEMENT =====
    lines.append("""
// ===== DATA MANAGEMENT =====
function showDataMgmt() {
  document.getElementById('dataMgmtOverlay').classList.add('show');
}

function hideDataMgmt() {
  document.getElementById('dataMgmtOverlay').classList.remove('show');
}

function exportData() {
  const data = {
    version: 2,
    exportedAt: new Date().toISOString(),
    catches: getCatches()
  };
  
  const blob = new Blob([JSON.stringify(data, null, 2)], {type:'application/json'});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = '낚시친구_데이터_'+new Date().toISOString().split('T')[0]+'.json';
  a.click();
  URL.revokeObjectURL(url);
  showAlert('📤','데이터가 내보내졌습니다!');
}

function importData(e) {
  const file = e.target.files[0];
  if(!file) return;
  
  const reader = new FileReader();
  reader.onload = function(ev) {
    try {
      const data = JSON.parse(ev.target.result);
      if(!data.catches || !Array.isArray(data.catches)) {
        showAlert('❌','올바른 데이터 파일이 아닙니다');
        return;
      }
      
      const existing = getCatches();
      const merged = [...data.catches, ...existing];
      setCatches(merged);
      
      showAlert('📥','데이터를 가져왔습니다! ('+data.catches.length+'건)');
      renderCatchList();
      renderMapMarkers();
      renderGallery();
      updateGalleryBadge();
    } catch(err) {
      showAlert('❌','파일을 읽을 수 없습니다: '+err.message);
    }
  };
  reader.readAsText(file);
  e.target.value = '';
}

function confirmReset() {
  showModal('🗑️ 데이터 초기화',
    '모든 낚시 기록이 영구 삭제됩니다. 계속하시겠습니까?',
    '초기화', function() {
      setCatches([]);
      resetForm();
      renderCatchList();
      renderMapMarkers();
      renderGallery();
      updateGalleryBadge();
      hideModal();
      showAlert('🗑️','모든 데이터가 초기화되었습니다');
    },
    true
  );
}
""")
    
    # ===== MODAL/ALERT =====
    lines.append("""
// ===== MODAL & ALERT =====
function showModal(title, text, confirmText, onConfirm, isDanger) {
  document.getElementById('modalTitle').textContent = title;
  document.getElementById('modalText').textContent = text;
  const btn = document.getElementById('modalConfirmBtn');
  btn.textContent = confirmText || '확인';
  btn.className = isDanger ? 'btn-danger' : 'btn-primary';
  btn.onclick = onConfirm;
  document.getElementById('modalOverlay').classList.add('show');
  // Remove default dismiss
  document.querySelector('#modalActions .btn-dismiss').style.display = 'inline-block';
  document.querySelector('#modalActions .btn-dismiss').onclick = hideModal;
}

function showAlert(title, text) {
  document.getElementById('modalTitle').textContent = title;
  document.getElementById('modalText').textContent = text;
  document.getElementById('modalConfirmBtn').textContent = '확인';
  document.getElementById('modalConfirmBtn').className = 'btn-primary';
  document.getElementById('modalConfirmBtn').onclick = hideModal;
  document.querySelector('#modalActions .btn-dismiss').style.display = 'none';
  document.getElementById('modalOverlay').classList.add('show');
}

function hideModal() {
  document.getElementById('modalOverlay').classList.remove('show');
}
""")
    
    # ===== DEMO DATA =====
    lines.append("""
// ===== DEMO DATA =====
function seedDemoData() {
  const existing = getCatches();
  if(existing.length > 0) return; // Don't overwrite
  
  const demoCatches = [];
  const now = new Date();
  
  const demoSpecies = [1,2,3,4,5,6,10,14,17,26,27,29,31,32];
  const demoWeathers = ['맑음','맑음','흐림','맑음','비','맑음','흐림','맑음'];
  const tidePhases = ['간조','썰물','밀물','만조','썰물','만조','간조','밀물'];
  
  for(let i=0; i<20; i++) {
    const daysAgo = Math.floor(i * 3.5);
    const d = new Date(now);
    d.setDate(d.getDate() - daysAgo);
    d.setHours(Math.floor(Math.random()*18)+4);
    d.setMinutes(Math.floor(Math.random()*60));
    
    const dateStr = d.toISOString().split('T')[0];
    const timeStr = d.getHours().toString().padStart(2,'0')+':'+d.getMinutes().toString().padStart(2,'0');
    const spIdx = Math.floor(Math.random()*demoSpecies.length);
    const ptIdx = Math.floor(Math.random()*FISHING_POINTS.length);
    const pt = FISHING_POINTS[ptIdx];
    
    demoCatches.push({
      id: 'demo_'+i+'_'+Date.now(),
      species: demoSpecies[spIdx],
      date: dateStr,
      time: timeStr,
      lat: pt.lat + (Math.random()-0.5)*0.02,
      lng: pt.lng + (Math.random()-0.5)*0.02,
      photoBase64: null,
      photoTime: null,
      size: Math.round((15 + Math.random()*40)*10)/10,
      weight: Math.round((0.3 + Math.random()*3)*10)/10,
      bait: ['새우','갯지렁이','크릴','오징어','워커','에기'][Math.floor(Math.random()*6)],
      crowd: Math.floor(Math.random()*5)+1,
      weather: demoWeathers[Math.floor(Math.random()*demoWeathers.length)],
      tide: tidePhases[Math.floor(Math.random()*tidePhases.length)],
      notes: ['','','좋은 포인트!','다시 올 곳!','초보도 가능','짜릿한 손맛'][Math.floor(Math.random()*6)],
      timeOfDay: getTimeOfDay(timeStr)
    });
  }
  
  setCatches(demoCatches);
}
""")
    
    # ===== INIT =====
    lines.append("""
// ===== INIT =====
document.addEventListener('DOMContentLoaded', function() {
  // Apply theme
  const settings = getSettings();
  applyTheme(settings.darkMode !== false);
  
  // Seed demo data
  seedDemoData();
  
  // Init map
  initMap();
  
  // Style crowd buttons
  setCrowd(3);
  
  // Render initial views
  renderCatchList();
  renderGallery();
  
  // Update gallery badge
  updateGalleryBadge();
  
  // Handle map resize
  setTimeout(() => { if(APP.map) APP.map.invalidateSize(); }, 300);
});
</script>
</body>
</html>""")
    
    return '\n'.join(lines)

if __name__ == '__main__':
    html = build_html()
    out_path = '/Users/joseph/dev/joseph/fishing-app/fishing-app.html'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    size = len(html.encode('utf-8'))
    lines_count = html.count('\n') + 1
    print(f"Written {out_path}")
    print(f"Size: {size:,} bytes ({size/1024:.1f} KB)")
    print(f"Lines: {lines_count:,}")
