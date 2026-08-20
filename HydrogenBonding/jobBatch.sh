#!/bin/bash

while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        read -r pth dir fnm rep scr<<< "$line"
	echo "$pth $dir $fnm $rep $scr"
	sed "s|HB|${dir}HB|" $scr > calc.sh
	sbatch calc.sh $pth $dir $fnm $rep 
done < batch.in
exit
