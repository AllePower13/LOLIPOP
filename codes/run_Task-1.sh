#!/bin/bash
#SBATCH --job-name=Montanarini_LOLIPOP
#SBATCH --output=output_%j.txt
#SBATCH --error=error_%j.txt
#SBATCH --time=20:00:00

echo $PATH

export PATH=/perm/ecme0663/conda/envs/climtools/bin:${PATH}

python Task-1_N2O-Profiles-Ensambles.py

echo "Job completato."
