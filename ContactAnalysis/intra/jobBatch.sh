#!/bin/bash
while IFS= read -r line; do
        if [[ "${line:0:1}" == "#" ]]; then
                continue
        fi
        echo "$line"
		# p1 = particle type 1; p2 = particle type 2
		# Calculate the distance between all particle pairs (p1,p2)
        read -r pth dir rep p1 p2 dist<<< "$line" 
	
	mkdir -p ${dir}_${rep}
	
	## Make index file w/ all selections. These are for limiting contacts
	## to within a single peptide (intramolecular)
	input=""
	for i in {1..1200..30}; do
		echo $i $(($i+29)) $(($i/30))
		st=$i ; en=$(($i+29)) ; j=$(($i/30))
		input+="ri$st-$en&\"$p1\"\nri$st-$en&\"$p2\"\n" 	
	done
	input+="q\n"
	
	echo -e $input | gmx make_ndx\
		-f $pth/whole_nw.tpr -n ${pth}/nw.ndx -o ${dir}_${rep}/mindist.ndx
	
	for i in {1..1200..30}; do
		echo $i $(($i+29)) $(($i/30))
		st=$i ; en=$(($i+29)) ; j=$(($i/30))

		## Compute either in series or parallel via slurm
		echo -e "r_${st}-${en}_&_$p1\nr_${st}-${en}_&_$p2\n" | gmx mindist\
			-f $pth/whole_nw.xtc\
			-s $pth/whole_nw.tpr\
			-on ${dir}_${rep}/intra${j}.xvg\
			-n ${dir}_${rep}/mindist.ndx\
			-d ${dist}

		cmmd="echo -e \"r_${st}-${en}_&_$p1\nr_${st}-${en}_&_$p2\n\" | gmx mindist\
			-f $pth/prod_nw.xtc\
			-s $pth/whole_nw.tpr\
			-on ${dir}_${rep}/intra${j}.xvg\
			-n ${dir}_${rep}/mindist.ndx\
			-d ${dist}"
		#sbatch --wrap="$cmmd"
	done
	rm -f \#mindist.xvg.* ${dir}_${rep}/\#*.xvg 
done < batch.in
exit
