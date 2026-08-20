#!/bin/bash

while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
        read -r pth dir rep amideH<<< "$line" 
	
	## NOTE: check amide hydrogen name before running!
	echo -e "secstruct ss nameh ${amideH}"\
	"out ${dir}_${rep}_dssp.out sumout ${dir}_${rep}_sum.out\n"\
	"run\n"\
	"write ${dir}_${rep}_sheet.out ss[Bridge] ss[Extended]\n"\
	"write ${dir}_${rep}_avg.out ss[avgss]"> ss.in
	
	#conda activate AmberTools22
	cpptraj -p $pth/prod_nw_bm.pdb -y $pth/prod_nw_bm.xtc -i ss.in
	#conda deactivate

done < batch.in
