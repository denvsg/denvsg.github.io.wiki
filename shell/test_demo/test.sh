#!bash

set -x

hvigor -v &> /dev/null
if ! hvigor -v ;then
  hvigor clean assembleHap
else
  npm run build
fi


hvigor -v &> /dev/null
if [ $? -eq 0 ];then
  hvigor clean assembleHap
else
  npm run build
fi