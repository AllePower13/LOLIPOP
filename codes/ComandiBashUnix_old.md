# Comandi Unix

## Indice

1. [__Navigazione nel file system__](#navigazione-nel-file-system)
2. [__Manipolazione di files__](#manipolazione-di-files)
3. [__Networking__](#networking)
4. [__Comandi e interazione con l'ambiente unix__](#comandi-e-interazione-con-lambiente-unix)
5. [__Slurm__](#slurm)

___Nota bene:___ Per avere delucidazioni sull'utilizzo o su eventuali opzioni dei comandi digitare nel terminale: __man__ "nome del comando".
___

## Navigazione nel file system {#navigazione-nel-file-system}

1. Andare in una directory:
   `cd` "directory path"
2. Tornare indietro alla directory precedente/padre
   `cd ..` o `cd ../`
3. Listare i file contenuti in una directory
   `ls`
   - Listare i file contenuti in una directory e avere maggiori info sugli stessi, mostrare anche i files nascosti
      - `ls -l`
      - `ls -la`
4. Rimuovere eliminare uno o più files:
   `rm` "nome del file"
   - Eliminare tutti i file precedenti una certa data
 `find /path/ -type f -not -newermt "YYYY-MM-DD" -delete`
5. Rimuovere una o più directory vuote:
   `rmdir` "nome della directory"
   - Se la cartella non è vuota:
   `rm -r` "nome della directory"
   - Se si vuole che venga chiesta una conferma per i files contenuti:
   `rm -ri` "nome directory"
6. Spostare (o rinominare) un file o cartella da una directory ad un altra:
   `mv` "path del file" "nuovo path" (opzione -i per chiedere conferma: mv -i "path" "nuovo path").
   _Nota bene_: se la directory di partenza e di arrivo è la stessa questo comando corrisponda ad un rinomina/renaming del file. All'interno di un ciclo:
   `for file in Task7_*; do newname=$(echo $file | sed 's/Task7_/Task8_/'); mv $file $newname; done`
7. Rinominare un file:
   `rename` \[opzioni] espressione_regolare file1 file2 ...
   ad esempio rename 's/Task7_/Task8_/' Task7_\* dove 's' sta per sostituisci, /Task7_/ è la parte da sostituire all'interno dei files, /Task8_/ è la parte con cui va sostituito.
8. Creare/Generare un nuovo file
   `touch` file_name.estensione
   in caso di più file da creare contemporaneamente:
   `touch file1.txt, file2.pdf, file3.jpg`
   altri modi per farlo:
   - usando il redirection operator:
   `>` file1.txt (`>` operator will overwrite an existing file, while the `>>` operator will append the output to the file)
   - cat command: (usato principalmente per leggere e concatenare files)
   `cat > file1.txt`
   - usando il echo command:
   `echo "Some line" > file1.txt` (echo command prints the strings that are passed as arguments to the standard output, which can be redirected to a file. If you want to create an empty simply use: echo > file.txt)
9. Creare una directory:
   `mkdir` "nome directory"
10. Aprire un file di testo (.txt) da terminale con editor di testo a riga di comando:
   `nano` nome_del_tuo_file.txt
   `vim` nome_del_tuo_file.txt
   `emacs` nome_del_tuo_file.txt
   (Ogni editor: "nano", "vim", "emacs" ha comandi e proprietà specifiche)

___

## Manipolazione di files {#manipolazione-di-files}

1. Creare una copia di tutti i file in una directory cambiandone il formato:
   `ls -1 *pdf > lista; sed -i -e 's/\.pdf//' lista; for fi in $(cat lista); do if ! [ -f ${fi}.png ]; then convert -density 150 -colorspace sRGB ${fi}.pdf -quality 100 ${fi}.png; fi; done`
2. N° elementi in una cartella:
   `ls | wc -l`
3. Salvare tutto quanto viene stampato in output sul terminale su un file di log:
   'python tuo_script.py > log_output.txt'
   - Per aggiungere roba al file senza sovrascriverlo invece:
   `python tuo_script.py >> log_output.txt`
4. Copiare un file:
   `cp` directory/nome_file directory/nome_file
   - Per copiare un'intera cartella:
   `cp -R` directory/ nuova_directory/

___

## Networking {#networking}

1. Lanciare il segnale ssh di collegamento ad un server da terminale:
   `ssh` opzioni nome_utente@server nome_utente@metodo-di-collegamento
   esempio:
   `ssh -J ecme0663@jump.ecmwf.int ecme0663@hpc-login`
2. Mandare una copia di un file tra due directory, queste possono essere anche di due computer diversi collegati in ssh:
   `scp` "nome server":'directory di partenza' 'directory di arrivo' ---> lanciato dal terminale client
   per esempio:
   `scp montanarini@tintin.bo.isac.cnr.it:'directory di partenza' 'directory di arrivo'`
   `scp ecme0663@hpc-login:/perm/ecme0663/LOLIPOP/images/Task-1-N2O-Profiles/No_title/* C:\Users\aless\Desktop`
   - per spostare una cartella:
   `scp -r 2222 montanarini@hobbes.bo.isac.cnr.it:/home/montanarini/images/ C:\Users\aless\Desktop\`
   - Specifies the port to connect to on the remote host:
   `scp -P 2222 montanarini@hobbes.bo.isac.cnr.it:'directory di partenza' 'directory di arrivo'`
3. Aprire un terminale che non viene chiuso quando viene chiuso il terminale/interrotta la connessione:
   `screen -l`
   - Visualizzare quali terminali di questo tipo sono tuttora aperti:
   `screen -ls`
   - Chiudere il terminale screen senza ucciderlo (quindi lasciandolo in background):
   `ctrl + a + d`
   - Uccidere (kill) il terminale (di qualsiasi tipo):
   `ctrl + d`
   - Allacciarsi ad un terminale screen in sospeso:
   se c'è un solo terminale
   `screen -R`
   in caso di più terminali screen aperti contemporaneamente
   `screen -r "nome terminale"`

___

## Comandi e interazione con l'ambiente _UNIX_ {#comandi-e-interazione-con-lambiente-unix}

1. Verificare la RAM:
   `free -h`
   - Aggiornare i dati sulla ram ogni 5 secondi:
   `watch -n 5 free -h`
2. Mostra tutti i processi in esecuzione:
   `ps-e`
   - Ultimi in esecuzione
   `top`
   - Visualizzare gli ultimi es: 20 processi e relativi dettagli (CPU, RAM…)
   `ps -aux | more -20`
   > ___a___ indica la visualizzazione dei processi di tutti gli utenti, ad eccezione di quei processi che non sono associati a un terminale, quindi che sono in background
   > ___u___ fornisce informazioni dettagliate sui processi.
   > ___x___ elenca i processi non associati ad un terminale. Sono processi che vengono avviati all'avvio e che sono in esecuzione in background.
   >> ___USER___: l'utente che esegue il processo.
   >> ___PID___: l'identificativo del processo
   >> ___%CPU___: la % di utilizzo della CPU
   >> ___%MEM___: la % di utilizzo della RAM
   >> ___VSZ___: la dimensione della memoria virtuale (Virtual Size) del processo, espressa in KiB.
   >> ___RSS___: la dimensione della memoria fisica (Resident Set Size) utilizzata dal processo.
   >> ___TTY___: è il terminale su cui è in esecuzione il processo. Un punto interrogativo nella colonna  significa che il processo non è collegato a nessun terminale, ma è in esecuzione in background.
   >> ___STAT___: è un codice identificativo dello stato del processo. Può essere _z_ (zombie), _S_ (sleeping), _R_ (in esecuzione: running) ....
   >> ___START___: l'ora di inizio del comando.
   >> ___TIME___: è la durata di esecuzione del processo
   >> __COMMAND__: indica il come del comando che ha lanciato il processo
   - Ordinare l'output (%mem = in base alla ram, %cpu in base alla CPU)
   `ps aux --sort=-%mem`
   - Trovare un processo specifico o una famiglia di processi:
   Visualizza tutti i processi ssh attivi:
   `pgrep ssh`
   Per avere dettagli sul singolo processo:
   `ps -e | grep` "PID del processo"
   `ps -aux | grep` "PID del processo"
   Processi del generico utente
   `ps -U` "utente"
3. Terminare / killare un processo:
   `kill` "PID del processo"
4. Verificare  informazioni pacchetto/libreria:
   `pip show` "nome_pacchetto"
5. Aggiornare libreria/pacchetto:
   `pip install --upgrade` "nome_libreria"
   - Se si vuole una specifica versione:
   `pip install nome_libreria==versione_desiderata`
6. Stampare un messaggio o il valore di una variabile nel terminale:
   `echo` variabile o messaggio tra ""
7. Creare una variaibile d'ambiente:
   `export` NOMEVARIABILE="valore"

___

## Slurm {#slurm}

__Documentazione:__
[Sito di slurm](https://slurm.schedmd.com/overview.html)
[hpc ECMWF](https://confluence.ecmwf.int/display/UDOC/HPC2020%3A+Writing+SLURM+jobs)

Per schedulare un job con SLURM (gestore del batch system) serve generare un file di batch, con l'estensione .sh (ad esempio run_task.sh) contenente l'intestazione, che si occupa di:

- Impostare l'ambiente per SLURM;
- Attivare l'ambiente virtuale;
- Eseguire o script.

Esempio:

```bash
#!/bin/bash
# The job name
#SBATCH --job-name=Montanarini_Task_1
# Set the error and output files
#SBATCH --output=output_%j.txt # Output del job, %j è l'ID del job
#SBATCH --error=error_%j.txt
# Set the initial working directory
#SBATCH --chdir=/perm/ecme0663/
# Choose the queue
#SBATCH --qos=nf
## or for ECS #SBATCH --qos=ef
# Wall clock time limit
#SBATCH --time=01:00:00 # Esempio: tempo massimo di esecuzione 1 ora
#SBATCH --mem=4G        # Esempio: memoria richiesta 4GB
# Altre opzioni SBATCH se necessarie # Errori del job
# Nota %j viene sostituito dall'ID del job SLURM, quindi avrai file di output e di errore separati per ogni esecuzione

# Aggiungere ambiente virtuale alla variabile locale di sistema (percorso assoluto, lo trovi facendo 'module load conda'; conda info --envs' per sapere gli ambienti disponibili e il loro path)
echo $PATH # Stampa il path

export PATH=/path/assoluto/al/tuo/ambiente/perm/ecme0663/conda/envs/climtools/bin:${PATH}

# Esecuzione dello script Python
python3 Task-1.py # Bisogna inserire il nome dell'interprete salvato nell'ambiente: è possibile sia salvato come python basta
# Alternativa se vuoi reindirizzare l'output dello script python in un file specifico
# python3 Task-1.py > output_python.txt

echo "Job completato." # Messaggio finale (opzionale)
```

Successivamente Occorre:

- Rendere eseguibile lo script Bash: chmod +x run_task.sh
- Sottometti il job con: sbatch run_task.sh
- Opzionali
  - Controllare lo stato dei job sottomessi: squeue -u nome_utente
  - Controllare in tempo reale lo stato dei job sottomessi: watch -n 1 squeue -u nome_utente
  - Uccidere il job: scancel ID job
