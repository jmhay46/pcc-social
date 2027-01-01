# 24 Dec: India v Sri Lanka, 2nd T20I (Cuttack), our sim before the match. sim.js plays it 100 times in the game's own
# quick sim; the five balls are recreated from the most typical game (game 3: IND 150/3, SL 141/7). usage: edit.py s | r
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
IN = (30, 90, 190); SL = (160, 90, 0)
short.build({"name": "2026-12-24-indsl-t20-2-sim", "out": "videos", "beats": [
  {"clip": "ctk-soorya6-b1", "pre": 34, "hold": 34, "flight": 28, "lines": [("WE SIMMED INDIA v SRI LANKA", 56, "ink"), ("HERE ARE THE HIGHLIGHTS", 50, IN)]},
  {"clip": "ctk-iyer6-b1", "pre": 30, "hold": 34, "flight": 28, "lines": [("SHREYAS IYER JOINS IN", 62, "ink"), ("INDIA FINISH ON 150/3", 54, IN)]},
  {"clip": "ctk-nissanka-b1", "pre": 34, "hold": 36, "flight": 28, "lines": [("SRI LANKA NEED 34 OFF 21", 62, "ink"), ("NISSANKA ON 47", 54, SL)]},
  {"clip": "ctk-shanaka6-b1", "pre": 34, "hold": 36, "flight": 28, "lines": [("33 OFF 19", 62, "ink"), ("SHANAKA IS STILL IN", 54, SL)]},
  {"clip": "ctk-axar3-b1", "pre": 38, "hold": 40, "flight": 28, "lines": [("16 NEEDED OFF 8", 62, "ink"), ("AXAR PATEL TO BOWL", 54, IN)]}],
  "outro": [("INDIA WIN BY 9 RUNS", 66, IN), ("IND 150/3, SL 141/7", 54, "ink"), ("THINK WE GOT IT RIGHT?", 62, "red"), ("TELL US IN THE COMMENTS", 48, "ink")],
  "outro_cy": 860, "outro_hold": 100, "music_seed": 973985}, sheet=sys.argv[1] == "s")
