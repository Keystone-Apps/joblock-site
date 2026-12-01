set -e
# Cuts the kept scenes out of the 55-second video (its voice lines included),
# puts the new captions on them and encodes the end card. Run caps.py first.
O=${1:?path to the 55-second trade-contractors video}; mkdir -p end; X=0.3; ENC="-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
seg(){ # name start end [overlay]
  if [ -n "$4" ]; then ffmpeg -loglevel error -y -ss $2 -to $3 -i $O -i $4 -filter_complex "[0:v][1]overlay=0:0" -an $ENC v_$1.mp4
  else ffmpeg -loglevel error -y -ss $2 -to $3 -i $O -an $ENC v_$1.mp4; fi
  ffmpeg -loglevel error -y -ss $2 -to $3 -i $O -vn -ac 2 -ar 48000 a_$1.wav; }
seg 1 0.00 4.65
seg 2 5.30 11.95 c2.png
seg 3 12.65 18.65 c3.png
seg 4 37.90 43.60 c4.png
seg 5 44.20 47.90 c5.png
ffmpeg -loglevel error -y -framerate 30 -i end/%04d.jpg $ENC v_6.mp4
ffmpeg -loglevel error -y -ss 48.50 -to 54.40 -i $O -vn -ac 2 -ar 48000 a_6.wav
