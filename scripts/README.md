# scripts

`banner.html`은 프로필 맨 위 배너(`profile/assets/banner.png`)의 원본입니다.
문구나 색을 바꾼 뒤 이 저장소 루트에서 아래 명령으로 다시 찍습니다 (macOS, Chrome 필요).

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --force-device-scale-factor=2 --virtual-time-budget=8000 --hide-scrollbars \
  --window-size=1280,400 --screenshot="$PWD/profile/assets/banner.png" "file://$PWD/scripts/banner.html"
```
