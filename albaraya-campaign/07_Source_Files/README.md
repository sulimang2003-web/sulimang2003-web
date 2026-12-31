# الملفات المصدرية
يحتاج: `pip install bpy numpy scipy opencv-python pillow` و ffmpeg.
1. `python3 audio.py 1` (أو 3 أو 6): الصوت
2. `python3 reel01.py anim freeze 0 90` ثم `ride 0 90` ثم `door 0 124`. مشاهد 03: ign 40، wheel/eng/tank/box 28، hero 150. مشاهد 06: macro 0 60، hero 0 96، hero 126 246
3. `python3 edit.py 01`: المونتاج والنصوص، والناتج في `out/`
4. `python3 posts.py moon 1 48` ثم `python3 poster.py post moon frames/hi_moon.png`: الإعلانات والأغلفة

## بقية الحملة
- `python3 audio2.py r02`: صوت أي ريل. `python3 reel02.py anim pull 0 92`: رندر لقطة. `python3 edit2.py 02`: المونتاج
- `bash master.sh`: ينفّذ كل ما في `jobs.txt` بالترتيب ويكمل من حيث توقف
- `python3 posts2.py p01 1 40` ثم `python3 poster2.py post p01 frames/hi_p01.png`
- `python3 covers2.py 02 1 40` ثم `python3 poster2.py cover 02 frames/hi_cover02.png`
- `python3 stories.py plate 01 1 40` ثم `python3 stories.py text 01 frames/hi_story01.png`
