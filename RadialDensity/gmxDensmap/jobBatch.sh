#!/bin/bash

while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
        read -r pth dir rep<<< "$line" 
	
	## Selection on backbone atoms and no waters
	## NOTE: you need a solvated trajectory to calculate the water density.
	input="WT4 !WT4 GC_GN_GO\n"
	input="TIP3 !TIP3 N_C_CA\n"
	echo -e ${input}| gmx densmap -f $pth/prod_ww.xtc\
		-s $pth/whole_ww.tpr\
		-od ${dir}_${rep}_pep.dat\
		-n $pth/ww.ndx\
		-b 50000 -e 100000 -dt 400\
		-bin 0.20 -amax 7 -rmax 7\
		-aver z

	cmmd="echo -e \"${input}\" | gmx densmap -f $pth/prod_ww.xtc\
                -s $pth/whole_ww.tpr\
                -od ${dir}_${rep}_pep.dat\
                -n $pth/ww.ndx\
                -b 200000 -e 300000 -dt 500\
                -bin 0.20 -amax 7 -rmax 7\
                -aver z"

	#sbatch --wrap="$cmmd"
	rm -f \#*
done < batchC36m.in
exit
