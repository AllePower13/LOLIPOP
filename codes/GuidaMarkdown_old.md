
# Guida Markdown

Installare su VSCODE Markdown Preview Enhanced e markdownlint

##### Paragrafo 0: Titoli

ci sono 6 diverse dimensioni di caratteri a cui viene data un'enfasi corrispondendte in termini di carattere (bold)

# Titolo1

## Titolo2

### Titolo3

#### Titolo4

##### Titolo5

###### Titolo6

##### Praragrafo 1: Prova

Paragrafo no titolo:
blablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablablabla

##### Paragrafo 2: Caratteri speciali

per interrompere visivamente con una linea orizzontale si usano o 3 under score: _ o 3 trattini: -:
___
i caratteri speciali vengono trattati con il back slash che precede il carattere:
\--------------------------------------------------------------------------------------------------
___

##### Paragrafo 3: Dare Enfasi

***altra frase di prova*** = sia bold che italic
**grassetto** = grassetto
*italic* = italic
~~barrato~~ = barrato
==evidenziatore== = evidenziato
$y = ax^2 + bx + c$ = notazione matematica
$\Delta \delta H_2O$ = funziona come per latex
___
Paragrafo 4: Citazioni
Citando l'IPCC:
> eliminare i comunisti
> eliminare i negazionisti
>> eliminare i complottisti
___

##### Paragrafo 4: Liste ordinate e non ordinate

- art. 1
- art. 2
- art. 3

1. uno
2. due
   1. sda
   2. scl
      - pwd
3. tre
   - primo
   - secondo

Checking list:

- [x] task1
- [x] task2
   descrzione task2 ecc ecc
- [ ] task3 non ancora completata

___

##### Paragrafo 5: Blocchi di codice

Sintassi: Si ottiene aprendo e chiudendo uno spazio con 3 apici generati premento ALT(sinistro)+96 come simbolo ASCII nella codifica UTF-8

```python
def preprocess_std_RM(var):
    if len(var) < 500*12:
        var.compute()
    else:
        var.isel(time=slice(500*12, None)).compute()
    return var
```

Per evidenziare del codice in linea senza creare un blocco isolato si usa il singolo apice così: `return pippo`.
___

##### Paragrafo 6: Immagini

sintassi: `![]()`
![Worms Armageddon](https://ilbosone.com/wp-content/uploads/666870.jpg.webp "copertina Worms")
dentro le [] ci va il: "alt", obbligatorio e in coda al link ci va il: "title" non obbligatorio.

##### Paragrafo 7: Link

Sintassi: `[]()`, oppure `<>` per mail o link non mascherati da titolo.

[Classificazione dei climi di Koppen](https://it.wikipedia.org/wiki/Classificazione_dei_climi_di_K%C3%B6ppen "link a wikipedia")

Sono un link *<https://it.wikipedia.org/wiki/Classificazione_dei_climi_di_K%C3%B6ppen>*

Questa è la mia mail:
<alessandro.montanarini@gmail.com>

##### Paragrafo 8: Tabelle

meglio generarle online e poi incollarle qua. E' come con il blocco appunti.

| Zona | MAX | MIN | + | - |
| :--| :---: | :---: | --: | --: |
|BP | 13 | 3 | +2 | v |
|AP | 12 | 3 | +1 | v |
|MA | 10 | 3 | +1 | +1 |
|AA | 7 | 0 | +1 | -1 |

##### Paragrafo 9: Note a piè di pagina

Sintassi: `[^1]` oppure `[^md]`
nel mezzo del cammin di nostra vita[^1], mi ritrovai per una selva oscura[^md]

[^1]: Si riferisce al percorso della sua esistenza
[^md]: la selva è lo smarrimento della retta via

##### paragrafo 10: Heading ID {#paragrafo10}

sono i riferimenti all'interno del testo, utilizzabili per esempio anche in un indice.
Sintassi: `{#label}` poi `[nome link](#label)`
Facciamo un sempio:
riferimento piazzato di fianco al titolo
chiamo il riferimento con [Cliccka per tornare al paragrafo 10](#paragrafo10)

##### Paragrafo 11: Definition list

servono per gli indici analitici simboli/equazioni ecc ecc. Si fanno come le definizioni dei dizionari chiave: valore.

Markdown
: tipo di file per la scrittura html semplificata
