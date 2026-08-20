#dataConfig.py

## SIRAH backmapped Intra
args5 = {"clist":["#67BB60","#4D7C4A","#3E5A3C"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbIntraPackedBM","title":"Avg Intra Hb Packed Sirah Backmapped","lastN":500}
dataSets5 = {
    "013_pkg_packed_CG.0" : ["013_pkg_packed_CG.0_run1_intra.out","013_pkg_packed_CG.0_run2_intra.out","013_pkg_packed_CG.0_run3_intra.out"],
    "012_pka_packed_CG.0" : ["012_pka_packed_CG.0_run1_intra.out","012_pka_packed_CG.0_run2_intra.out","012_pka_packed_CG.0_run3_intra.out"],
    "014_pkl_packed_CG.0" : ["014_pkl_packed_CG.0_run1_intra.out","014_pkl_packed_CG.0_run2_intra.out","014_pkl_packed_CG.0_run3_intra.out"],
    "016_pkkg_packed_CG.0" : ["016_pkkg_packed_CG.0_run1_intra.out","016_pkkg_packed_CG.0_run2_intra.out","016_pkkg_packed_CG.0_run3_intra.out"],
    "015_pkka_packed_CG.0" : ["015_pkka_packed_CG.0_run1_intra.out","015_pkka_packed_CG.0_run2_intra.out","015_pkka_packed_CG.0_run3_intra.out"],
    "017_pkkl_packed_CG.0" : ["017_pkkl_packed_CG.0_run1_intra.out","017_pkkl_packed_CG.0_run2_intra.out","017_pkkl_packed_CG.0_run3_intra.out"]
}

## SIRAH backmapped Inter
args4 = {"clist":["#67BB60","#4D7C4A","#3E5A3C"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbInterPackedBM","title":"Avg Inter Hb Packed Sirah Backmapped","lastN":500}
dataSets4 = {
    "013_pkg_packed_CG.0" : ["013_pkg_packed_CG.0_run1_inter.out","013_pkg_packed_CG.0_run2_inter.out","013_pkg_packed_CG.0_run3_inter.out"],
    "012_pka_packed_CG.0" : ["012_pka_packed_CG.0_run1_inter.out","012_pka_packed_CG.0_run2_inter.out","012_pka_packed_CG.0_run3_inter.out"],
    "014_pkl_packed_CG.0" : ["014_pkl_packed_CG.0_run1_inter.out","014_pkl_packed_CG.0_run2_inter.out","014_pkl_packed_CG.0_run3_inter.out"],
    "016_pkkg_packed_CG.0" : ["016_pkkg_packed_CG.0_run1_inter.out","016_pkkg_packed_CG.0_run2_inter.out","016_pkkg_packed_CG.0_run3_inter.out"],
    "015_pkka_packed_CG.0" : ["015_pkka_packed_CG.0_run1_inter.out","015_pkka_packed_CG.0_run2_inter.out","015_pkka_packed_CG.0_run3_inter.out"],
    "017_pkkl_packed_CG.0" : ["017_pkkl_packed_CG.0_run1_inter.out","017_pkkl_packed_CG.0_run2_inter.out","017_pkkl_packed_CG.0_run3_inter.out"]
}

## SIRAH backmapped All
args3 = {"clist":["#67BB60","#4D7C4A","#3E5A3C"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbAllPackedBM","title":"Avg Total Hb Packed Sirah Backmapped","lastN":500}
dataSets3 = {
    "013_pkg_packed_CG.0" : ["013_pkg_packed_CG.0_run1_all.out","013_pkg_packed_CG.0_run2_all.out","013_pkg_packed_CG.0_run3_all.out"],
    "012_pka_packed_CG.0" : ["012_pka_packed_CG.0_run1_all.out","012_pka_packed_CG.0_run2_all.out","012_pka_packed_CG.0_run3_all.out"],
    "014_pkl_packed_CG.0" : ["014_pkl_packed_CG.0_run1_all.out","014_pkl_packed_CG.0_run2_all.out","014_pkl_packed_CG.0_run3_all.out"],
    "016_pkkg_packed_CG.0" : ["016_pkkg_packed_CG.0_run1_all.out","016_pkkg_packed_CG.0_run2_all.out","016_pkkg_packed_CG.0_run3_all.out"],
    "015_pkka_packed_CG.0" : ["015_pkka_packed_CG.0_run1_all.out","015_pkka_packed_CG.0_run2_all.out","015_pkka_packed_CG.0_run3_all.out"],
    "017_pkkl_packed_CG.0" : ["017_pkkl_packed_CG.0_run1_all.out","017_pkkl_packed_CG.0_run2_all.out","017_pkkl_packed_CG.0_run3_all.out"]
}

## Atomistic plots (charmm36m) Intra
args2 = {"clist":["#4c5abb","#3F467D","#35395B"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbIntraPackedAA","title":"Avg Intra Hb Packed charmm36m","lastN":3000}
dataSets2 = {
    "006_pkg_packed_AA" : ["006_pkg_packed_AA_run1_intra.out"],
    "007_pka_packed_AA" : ["007_pka_packed_AA_run1_intra.out"],
    "008_pkl_packed_AA" : ["008_pkl_packed_AA_run1_intra.out"],
    "009_pkkg_packed_AA" : ["009_pkkg_packed_AA_run1_intra.out"],
    "010_pkka_packed_AA" : ["010_pkka_packed_AA_run1_intra.out"],
    "011_pkkl_packed_AA" : ["011_pkkl_packed_AA_run1_intra.out"]
}

## Atomistic plots (charmm36m) Inter
args1 = {"clist":["#4c5abb","#3F467D","#35395B"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbInterPackedAA","title":"Avg Inter Hb Packed charmm36m","lastN":3000}
dataSets1 = {
    "006_pkg_packed_AA" : ["006_pkg_packed_AA_run1_inter.out"],
    "007_pka_packed_AA" : ["007_pka_packed_AA_run1_inter.out"],
    "008_pkl_packed_AA" : ["008_pkl_packed_AA_run1_inter.out"],
    "009_pkkg_packed_AA" : ["009_pkkg_packed_AA_run1_inter.out"],
    "010_pkka_packed_AA" : ["010_pkka_packed_AA_run1_inter.out"],
    "011_pkkl_packed_AA" : ["011_pkkl_packed_AA_run1_inter.out"]
}

## Atomistic plots (charmm36m) All
args0 = {"clist":["#4c5abb","#3F467D","#35395B"]*3,"xlabel":["pkg","pka","pkl","pkkg","pkka","pkkl"],\
        "out":"bbHbAllPackedAA","title":"Avg Total Hb Packed charmm36m","lastN":3000}
dataSets0 = {
    "006_pkg_packed_AA" : ["006_pkg_packed_AA_run1_all.out"],
    "007_pka_packed_AA" : ["007_pka_packed_AA_run1_all.out"],
    "008_pkl_packed_AA" : ["008_pkl_packed_AA_run1_all.out"],
    "009_pkkg_packed_AA" : ["009_pkkg_packed_AA_run1_all.out"],
    "010_pkka_packed_AA" : ["010_pkka_packed_AA_run1_all.out"],
    "011_pkkl_packed_AA" : ["011_pkkl_packed_AA_run1_all.out"]
}
