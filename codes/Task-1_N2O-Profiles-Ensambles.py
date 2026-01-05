# import libraries
import os
import sys
from datetime import datetime
import numpy as np
import xarray as xr
#import pandas as pd
#import netCDF4
#import pickle
#import matplotlib as mpl
#import matplotlib.pyplot as plt
#import matplotlib.ticker as mticker
#import cartopy as cart
#import cartopy.crs as ccrs
#import cartopy.feature as cfeature
#import cartopy.util as cutil
#import climtools_lib as ctl
#import AllePowerFunctions as apf
"""
Elaborazione computazionalmente efficace (richiede meno RAM),
formalemnte illecita ma necessaraia:
Media d'ensemble come medeia sugli ensemble members delle medie dei singoli membri sul tempo.
Ogni membro dunque è considerato un ensemble i cui membri sono gli anni.
"""
print('Script started at: ', datetime.now())
time_start = datetime.now()

################################### Directories ###################################

Dir_common_personal = '/perm/ecme0663/LOLIPOP/'
Dir_common_data = '/ec/res4/scratch/ccff/ece3/'
Directories = '{}/cmorized/cmor_20{}/CMIP6/CMIP/EC-Earth-Consortium/EC-Earth3/amip/r*/Amon/{}/gr/v*/*.nc'
        # 1°{} Nomi simulazioni ensambles clo1...lol0;
        # 2°{} anni delle simulazioni nel range(0,14);
        # 3° * runs: r sono le IC, i (non me lo ricordo), p è la fisica utilizzata, f forzatura;
        # 4°{} variaibli: ta, tas, rlut, rlutcs;
        # 5° * versione: in che giorno sono stati generati.
Dir_output = 'outputs/Task-1-N2O-Profiles/'
Dir_images = 'images/Task-1-N2O-Profiles/'
Dir_images_title = 'images/Task-1/Title/'
Dir_images_notitle = 'images/Task-1/No_title/'

############################## Data Acquisition ###################################

# Creazione del dizionario contenente i Dataset dai file .nc
Datasets = {}
# Creazione del dizionario contenente i membri dei due gruppi d'ensemble
control_dict = {}
waccm_dict = {}
# Definisco i dizionari ddei risultati d'ensamble dei due gruppi
control_dict_ens = {}
waccm_dict_ens = {}
# Definisco il dizionario contenente i risultati d'ensemble
elaborated_dict = {}

# Keys of managed variables for 'Dataset'
variables = ['tas', 'ta', 'rlut', 'rlutcs']
# Keys of ensamble results for 'elaborated_dict'
elaboration = ['discrep', 'error', 'mean_error']
# Keys of statistics for the two ensemble group: 'control_dict_ens'; 'waccm_dict_ens'
statistics = ['mean', 'SEM']

# Somma tutti gli elementi: file e directory.
Years_numb = sum(1 for item in os.listdir(Dir_common_data +'lol0/cmorized/'))
# Conta i file che contengono una specifica stringa nel loro nome
Members_numb = sum(1 for filename in os.listdir(Dir_common_data) if 'clo' in filename)
# List of datasets
datasets_names_lol0 = ['lol0'] + [('clo'+ str(1+i)) for i in range(Members_numb)]
datasets_names_lol1 = ['lol1'] + [('wlo'+ str(1+i)) for i in range(Members_numb)]
datasets_names = datasets_names_lol0+datasets_names_lol1

# Years
Years_suffix = [] # list for 2° path format (it's a year variation)
for i in range(Years_numb):
   if i<10: Years_suffix.append("0"+str(i))
   else: Years_suffix.append(str(i))

print("Start computing... \nFirst loop")
# Riempimento del dizionario
for dataset in datasets_names:
    print("Single dataset managment at a time: ", dataset)
    time_in = datetime.now()
    # Controllo e crazione dizionari annidati
    if dataset not in Datasets:
        Datasets[dataset] = {}
    if dataset not in (control_dict or waccm_dict):
        if dataset in datasets_names_lol0: 
            control_dict[dataset] = {}
        elif dataset in datasets_names_lol1: 
            waccm_dict[dataset] = {}

    for var in variables:
        if var not in Datasets[dataset]:  # Controlla se il dizionario per la variabile esiste, altrimenti crealo
            Datasets[dataset][var] = {}

        for year in Years_suffix:
            # Per ogni 'chiave' del dizionario assegno come 'valore' il contenuto (dell'apertura ed acquisizione in memoria) del file .nc
            Datasets[dataset][var][year] = xr.open_mfdataset(Dir_common_data + Directories.format(dataset, str(year), var))
                   
        # Concatenare lungo una dimensione, tutti i file .nc
        Datasets[dataset][var] = xr.concat((Datasets[dataset][var][year] for year in Years_suffix), dim='time')#--->riassegno alla stessa chiave del dizionario il dataset riunificato
        # Usare .sel(time=slice('2000-01-01','2001-01-01')) per fare i controlli

        ################################### Data managment ################################
        # Coordinate uptake
        if (dataset == 'lol0' and var == 'ta'):
            lon = Datasets['lol0']['ta']['lon'];
            lat = Datasets['lol0']['ta']['lat'];
            time = Datasets['lol0']['ta']['time'];
            plev = Datasets['lol0']['ta']['plev'];

        if var == "tas":
            continue
        else:
            if (dataset in datasets_names_lol0) and (var not in control_dict[dataset]):
                control_dict[dataset][var] = {}
                # Media sugli anni e sulla longitudine
                control_dict[dataset][var] = Datasets[dataset][var][var].mean('time').mean('lon')
                # Assegniamo una cooridnata "member" ai dizionari
                control_dict[dataset][var] = control_dict[dataset][var].assign_coords(member=dataset)
            elif (dataset in datasets_names_lol1) and (var not in waccm_dict[dataset]):
                waccm_dict[dataset][var] = {}
                waccm_dict[dataset][var] = Datasets[dataset][var][var].mean('time').mean('lon')
                waccm_dict[dataset][var] = waccm_dict[dataset][var].assign_coords(member=dataset)
            else:
                raise ValueError("Gh'è quel che tòca, stampet \'dataset\' e \'var\'.")
    time_fin = datetime.now()
    #print("Dataset ", dataset, " Took: ", time_fin-time_in)
            
################################# Ensamble managment ##############################
for var in variables:
    print("Ensamble analysis by variaibles, \nVariable: ", var)
    time_in = datetime.now()

    if var != 'tas':
      
        # Definizione delle chiavi dei dizionari
        if var not in (control_dict_ens and waccm_dict_ens and elaborated_dict):
            control_dict_ens[var] = {}
            waccm_dict_ens[var] = {}
            elaborated_dict[var] = {}
        for stat in statistics:
            if stat not in (control_dict_ens[var] and waccm_dict_ens[var]):
                control_dict_ens[var][stat] = {}
                waccm_dict_ens[var][stat] = {}
        for elab in elaboration:
            if elab not in elaborated_dict[var]:
                elaborated_dict[var] = {}

        # Compattazione dei vari membri d'ensemble
        control_dict_ens[var] = xr.concat([control_dict[dataset][var] for dataset in datasets_names_lol0],
                                          dim=xr.DataArray(datasets_names_lol0, dims="member", name="member")) # Aggiungi i nomi come coordinate
        waccm_dict_ens[var] = xr.concat([waccm_dict[dataset][var] for dataset in datasets_names_lol1],
                                        dim=xr.DataArray(datasets_names_lol1, dims="member", name="member"))
        # Dataset contente le medie temporali dei membri d'ensemble
        Dataset_saving_lol0_ens = xr.Dataset({f"control_dict_ens_{var}": control_dict_ens[var]})
        Dataset_saving_lol1_ens = xr.Dataset({f"waccm_dict_ens_{var}": waccm_dict_ens[var]})
        #Dataset_saving_lol1_ens.to_netcdf(Dir_common_personal + Dir_output + f'WACCM_Members-{var}.nc', mode='w', compute=True)

        for stat in statistics:
            if stat == 'mean':
                # Ensemble mean
                control_dict_ens[var][stat] = control_dict_ens[var].mean(dim="member")
                waccm_dict_ens[var][stat] = waccm_dict_ens[var].mean(dim="member")
                # Discrepanza
                elaborated_dict[var]['discrep'] = waccm_dict_ens[var]['mean'] - control_dict_ens[var]['mean']
            elif stat == 'SEM':
                # Mean standard error evaluation (SEM)
                control_dict_ens[var][stat] = control_dict_ens[var].std(dim="member")/np.sqrt(len(datasets_names_lol0))
                waccm_dict_ens[var][stat] = waccm_dict_ens[var].std(dim="member")/np.sqrt(len(datasets_names_lol1))
                # Total SEM
                elaborated_dict[var]['error'] = waccm_dict_ens[var][stat] + control_dict_ens[var][stat]
                # Mean SEM
                elaborated_dict[var]['mean_error'] = elaborated_dict[var]['error']/2
    
    else:
        continue

    ################################### Data Saving ################################
    # Salvataggio 'var' in file .nc
    # Creazione del Dataset contenente i DataArray
    Dataset_saving = xr.Dataset({f"elaborated_dict_{var}_discrep": elaborated_dict[var]['discrep'],
                                f"elaborated_dict_{var}_error": elaborated_dict[var]['error'],
                                f"elaborated_dict_{var}_mean_error": elaborated_dict[var]['mean_error'],
                                "lat": Datasets['lol0']['ta']['lat'],
                                "lon": Datasets['lol0']['ta']['lat'],
                                "plev": Datasets['lol0']['ta']['plev'],
                                f"elaborated_control_dict_{var}_mean": control_dict_ens[var]['mean'].drop_vars(["mean", "SEM"], errors="ignore"),
                                f"elaborated_control_dict_{var}_sem": control_dict_ens[var]['SEM'].drop_vars(["mean", "SEM"], errors="ignore"),
                                f"elaborated_waccm_dict_{var}_mean": waccm_dict_ens[var]['mean'].drop_vars(["mean", "SEM"], errors="ignore"),
                                f"elaborated_waccm_dict_{var}_sem": waccm_dict_ens[var]['SEM'].drop_vars(["mean", "SEM"], errors="ignore")})
    # Dataset_saving = xr.merge([Dataset_saving,
    #                            control_dict_ens[var]['mean'].to_dataset(name="control_ta_mean"),
    #                            control_dict_ens[var]['SEM'].to_dataset(name="control_ta_sem"),
    #                            waccm_dict_ens[var]['mean'].to_dataset(name="waccm_ta_mean"),
    #                            waccm_dict_ens[var]['SEM'].to_dataset(name="waccm_ta_sem")])
    Dataset_saving.to_netcdf(Dir_common_personal + Dir_output + f'Ensembles-{var}.nc', mode='w', compute=True)
    # Dataset contente le medie dei membri d'ensemble
    Dataset_saving_lol0_ens.to_netcdf(Dir_common_personal + Dir_output + f'Control_Members-{var}.nc', mode='w', compute=True)
    Dataset_saving_lol1_ens.to_netcdf(Dir_common_personal + Dir_output + f'WACCM_Members-{var}.nc', mode='w', compute=True)
    
    time_fin = datetime.now()
    print("Variable ", var, " Took: ", time_fin-time_in)

time_end = datetime.now()
print('Script Ended at ', datetime.now())
print('Time employed: ', time_end-time_start)
sys.exit()