#!/bin/bash
sirah_pth="<path to your SIRAH package>/sirah_x2.2_20-07.ff/tools/sirah_vmdtk.tcl"

while IFS= read -r line; do
	if [[ "${line:0:1}" == "#" ]]; then
		continue
	fi
	echo "$line"
	read -r pth dir rep<<< "$line" 
	
	input="sirah_ss first 0 outname { byframe ${dir}_${rep}.xvg global ${dir}_${rep}_global.xvg mtx ${dir}_${rep}.mtx } \nexit\n"
	
	echo -e $input | vmd -dispdev text\
		-psf $pth/whole_nw.psf -xtc $pth/whole_nw.xtc -e ${sirah_pth}

done < batch.in
