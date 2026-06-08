# 낚시친구 (Fishing Companion) - 작업 지침

## 프로젝트
한국어 낚시 컴패니언 웹앱 (단일 HTML 파일, SPA)
- 작업 디렉토리: /Users/joseph/dev/joseph/fishing-app/
- 기존 파일: fishing-app.html (84KB, 낚시친구 v1, 4개 탭: 지도/기록/통계/타임라인)
- 목표: 이 파일을 완전히 업그레이드하여 map.aboutfishing.kr 보다 훨씬 더 다양하고 세련된 앱으로 재구축

## 필수 기능 (map.aboutfishing.kr 보다 우위에 있어야 함)

### 1. 사진 업로드 및 EXIF 시간 기록 (핵심 기능)
- 실제 파일 업로드 (HTML5 File API) - mock 제거
- 사진 촬영 시간(EXIF) 자동 추출 (exifr.js 라이브러리 사용)
- 사진 업로드 시 GPS 좌표도 EXIF에서 추출
- 촬영 시간 기준으로 통계: 언제 가장 잘 낚이는지 분석
- 이미지 썸네일 미리보기, 갤러리 뷰

### 2. 어종 데이터베이스
- 한국 연안 어종 DB 내장 (최소 30종 이상: 우럭, 광어, 농어, 숭어, 참돔, 감성돔, 벵에돔, 돌돔, 쥐치, 고등어, 삼치, 방어, 부시리, 갈치, 복어, 넙치, 볼락, 조기, 민어, 전갱이, 학꽁치, 꽁치, 멸치, 전어, 장어, 문어, 주꾸미, 낙지, 새우, 게 등)
- 각 어종별: 시즌, 선호 미끼, 수심, 서식 환경, 크기, 법적 포획 금지기간
- 낚시 기록 시 어종 자동완성 검색
- 어종별 통계 (가장 많이 잡은 어종, 월별 어종 분포)

### 3. 스마트 낚시 포인트 추천 (현재 위치 기반)
- 현재 위치 주변 낚시 포인트 추천
- 각 포인트: 어종 정보, 접근성, 추천 미끼, 물때 정보
- 포인트 정렬: 거리순, 인기순, 최근 조행순
- Naver Maps 또는 OpenStreetMap 기반 지도
- 포인트 클릭 시 상세 정보 패널

### 4. 혼잡도 / 사람 수
- 사용자가 포인트 방문 시 사람 수 기록 가능
- 시간대별/요일별 혼잡도 통계
- 혼잡도 아이콘 (여유/보통/붐빔)

### 5. 물때(조석) 정보
- 한국 연안 주요 포인트 물때 계산기
- 간만 시간 표시
- 물때별 조행 성공률 통계
- 사진 촬영 시간과 물때 매칭
- 월령/음력 기반

### 6. 낚시 성공률 상관관계 분석
- 시간대별 성공률 (새벽/아침/점심/오후/밤)
- 물때별 성공률
- 계절별/월별 성공률
- 날씨와의 상관관계 (기온, 풍향, 파고)
- 사진 찍은 시간 기준: 그때 낚시가 어땠는지 → 통계로 시각화
- "최고의 낚시 시간" 인사이트 제공

### 7. UI/UX 고도화
- map.aboutfishing.kr 보다 훨씬 세련된 디자인
- 반응형 (모바일 최적화 최우선)
- 다크모드/라이트모드 (기존 유지)
- 부드러운 애니메이션과 전환 효과
- 프로그레시브 웹앱(PWA) 요소
- 오프라인에서도 기본 기능 사용 가능 (localStorage)
- 데이터 내보내기/가져오기 (JSON)

### 8. 통계 대시보드 고도화
- Chart.js로 다양한 차트
- 월별/계절별 조행 추이
- 어종별 파이 차트
- 시간대별 히트맵
- 물때별 막대 차트
- 성공률 인사이트 카드

## 기술 스택
- 단일 HTML 파일 (모든 CSS/JS 인라인)
- Leaflet.js (지도) + OpenStreetMap 타일
- Chart.js (차트)
- exifr.js (EXIF 데이터 추출)
- localStorage (데이터 저장)
- 한국어 UI 전체
- 아이콘: 이모지(Emoji) 사용, 외부 아이콘 라이브러리 최소화
- 모바일 터치 최적화

## 데이터 구조 (localStorage)

```
{
  catches: [{
    id, species, location, lat, lng, date, time,
    photoData (base64 thumbnail), photoTime (EXIF),
    rating, notes, timeOfDay, multtae (물때 수치),
    crowdLevel (혼잡도), bait (미끼), weather (날씨)
  }],
  fishingPoints: [{
    name, lat, lng, region, description, species, port, rating, crowdData
  }],
  speciesDB: [{
    name, seasons, preferredBait, depth, habitat, size,禁漁期
  }]
}
```

## 인코딩
UTF-8, lang="ko", 한글 완벽 지원
