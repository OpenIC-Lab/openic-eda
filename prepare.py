from pathlib import Path
import shutil,sys
root=Path(sys.argv[1])
a=Path('analog')
d=root/'designs'
p=root/'pdks'
g=p/'volare/gf180mcu/versions/c6d73a35f524070e85faff4a6a9eef49553ebc2b/gf180mcuD'
def cp(src,target):
 target.parent.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(src,target)
for sub in ['libs.tech/'+i for i in ('ngspice','magic','netgen','klayout','xschem')]+['libs.ref/gf180mcu_fd_pr']:
 shutil.copytree(g/sub,a/'pdks/gf180mcuD'/sub,dirs_exist_ok=True,ignore=shutil.ignore_patterns('testing','__pycache__','.git','*.log','*.pyc'))
cp(g/'SOURCES',a/'pdks/gf180mcuD/SOURCES')
cp(p/'gf180mcu_src/gf180mcu_fd_pr/LICENSE',a/'pdks/gf180mcuD/LICENSE.fd_pr')
for f in ['TCAS-I-2022-599/experiments/iter_14_final_real_pdk/'+s for s in ('tb1_nom.cir','ldo_core.inc')]+['JSSC-2026-3181/evidence/p5/p5_p10mW_3v3.cir']:
 cp(d/f,a/'cases'/f)
cp(d/'.spiceinit',a/'spiceinit')
