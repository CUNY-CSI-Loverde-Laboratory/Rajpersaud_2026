#!/bin/bash

while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
        read -r pth dir rep <<< "$line" 
	
	python3 radDens.py $pth/whole_nw.gro\
		$pth/whole_nw.xtc\
		${dir}_${rep}

	cmmd="python3 radDens.py $pth/whole_nw.gro\
                $pth/prod_nw.xtc\
                ${dir}_${rep}"
	#sbatch --wrap="$cmmd"

done < batchM3A.in
exit
