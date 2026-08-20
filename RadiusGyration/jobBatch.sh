#!/bin/bash
while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
        read -r pth dir rep <<< "$line" 

	## Rg calculation is done over individual peptides.
	## Its fine if they jump around. Just make sure theyre whole.
	python3 calcRg.py $pth/whole_nw.gro\
		$pth/whole_nw.xtc\
		${dir}_${rep}

	#Use below if you have acess to a slurm-based system
	#with plenty of resources to burn through :]
	cmmd="python3 calcRg.py $pth/whole_nw.gro\
                $pth/prod_nw.xtc\
                ${dir}_${rep}"
	#sbatch --wrap="$cmmd"

done < batch.in
exit
