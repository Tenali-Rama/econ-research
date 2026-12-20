#!/bin/bash
# Run all Part A event-study jobs sequentially, fresh process each.
cd /home/ubuntu/projects/econ-research
for j in E01_event_ref2020 E02_event_drop2021 E04_2021_partly_treated E05_2021_fully_treated \
         E06_decomp_EUonly E07_decomp_nonEUonly E08_decomp_EUonly_ref2020 E09_decomp_nonEUonly_ref2020 \
         E10a_event_tercile_low E10b_event_tercile_mid E10c_event_tercile_high E11_event_gradient E12_gradient_sectorFE \
         E_grad_drop_steel E_grad_drop_aluminium E_grad_drop_fertilisers E_grad_drop_cement \
         E_grad_drop_hydrogen_other E_grad_drop_electricity; do
  echo "### job $j"
  ./venv/bin/python code/10_partA_eventstudies.py "$j" || echo "### job $j FAILED"
done
echo ALL_DONE
