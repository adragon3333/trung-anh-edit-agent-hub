import subprocess
from pathlib import Path
p=Path(__file__).parent
src=r'C:\Users\Admin\Videos\2026-11-27 15-21-43.mp4'
ff=r'C:\vonia\bin\ffmpeg.exe'
vf=r"fps=1/15,scale=960:-1,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{pts\:hms}':x=12:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.75"
subprocess.run([ff,'-v','error','-i',src,'-vf',vf,'-q:v','2',str(p/'frame-%03d.jpg'),'-y'],check=True)
for page,start in enumerate([1,11,21,31]):
 subprocess.run([ff,'-v','error','-start_number',str(start),'-i',str(p/'frame-%03d.jpg'),'-vf','tile=2x5','-frames:v','1',str(p/f'overview-{page+1}.jpg'),'-y'],check=True)
