# 
# pro_lig
#

from chemsh       import *

pro_water_shell = Fragment(coords='test_209.pqr')

a1_region = list(range(320, 336))

b1_region = list(range(4740, 4758))

indices_qm_region = a1_region + b1_region

qm_charge = round(pro_water_shell.charges[indices_qm_region].sum())

frag_qm_region = pro_water_shell.getSelected(indices_qm_region)

frag_qm_region.save('qm_region.pdb')

qm = ORCA(method='dft', functional='blyp', basis="3-21g", charge=qm_charge, dispersion='d3bj', maxiter=300)

mm = DL_POLY(ff='test_209.ff', dl_field_charges=True)

qmmm = QMMM(frag=pro_water_shell, qm_region=indices_qm_region, qm=qm, mm=mm, embedding='electrostatic')

my_opt = Opt(theory=qmmm, maxcycle=1000, maxene=2000)

my_opt.run()



