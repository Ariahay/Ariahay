"""The cut: when every shot, word and sound happens. 100 beats a minute, 30 pictures a second, so one beat is 18 pictures (0.6 s)."""
FPS=30; BEAT=.6
b=lambda x:int(round(x*18))
CUTS=[('phone',b(0)),('empty',b(4)),('bed',b(8)),('chair',b(10)),('walker',b(12)),('wchair',b(14)),('supplies',b(16)),('checklist',b(19)),('front',b(24)),('steps',b(27)),('ready',b(28)),('bedside',b(30)),('end',b(32)),('stop',b(46))]
START=dict(CUTS); TOTAL=START['stop']; SECS=TOTAL/FPS
# narration: file, start in seconds
VO=[('1',.86),('2',2.58),('3a',4.90),('3b',6.12),('3c',7.34),('3d',8.52),('3e',9.72),('4',11.34),('5',16.98),('6a',19.42),('6b',21.72),('es',25.22)]
