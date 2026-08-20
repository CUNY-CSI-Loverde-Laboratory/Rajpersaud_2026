#!/bin/bash

while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
        read -r pth dir rep p1 p2 dist<<< "$line" 
		sel="$p1\n$p2"
	
	#echo -e "$sel" | gmx mindist -f $pth/prod_nw.xtc\
        #        -s $pth/whole_nw.gro\
        #        -on ${dir}_${rep}.xvg\
        #        -n $pth/nw.ndx\
        #        -d $dist

	cmmd="echo -e \"$sel\" | gmx mindist -f $pth/whole_nw.xtc\
		-s $pth/whole_nw.gro\
		-on ${dir}_${rep}.xvg\
		-n $pth/nw.ndx\
		-d $dist"	
	sbatch --wrap="$cmmd"

	rm -f \#*
done < batch.in
exit
