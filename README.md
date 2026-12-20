# Detecció de blanqueig de capitals

Treball Final del Màster en Ciència de Dades de la Universitat Oberta de Catalunya.

Autora: Ainhoa Muñoz Zarate

Director: Francesc Julbe López

Repositori: <https://github.com/amunozzar/tfm-antiblanqueig>

## De què va

En aquest treball he estudiat com detectar transaccions de blanqueig de capitals amb el conjunt de dades sintètic IBM AML HI-Small. 

He començat per l'anàlisi de les dades i he acabat amb una plataforma que processa les transaccions minut a minut i les mostra en un quadre de comandament pensat per a que l'usi un analista.

Aquí hi ha tot el codi del treball i aquest és l'ordre en què el vaig fer:

1. La lectura i comprovació de les dades d'IBM, el pas dels imports a dòlars, les tipologies de blanqueig i l'anàlisi exploratòria.

2. La manera d'avaluar els models, les dades partides per ordre cronològic en tres plecs, capacitat de 240 alertes al dia i protocol congelat abans de mirar cap resultat.

3. Les variables de cada transacció, del comportament dels comptes i de les relacions entre comptes, sempre les he calculat només amb el passat.

4. Els models parteixen d'unes regles (E0), després passo a una regressió logística (E1), tinc 3 XGBoost amb cada vegada més variables (E2, E3 i E4), 4 xarxes neuronals de grafs (E5, GraphSAGE, i E6, Multi-GNN) i la combinació de l'XGBoost i l'E6, que és el model que fa servir la plataforma principalment, tot i que se'n poden triar d'altres.

5. L'explicació de les alertes, concretament, pels arbres faig servir TreeSHAP i per a les xarxes de grafs miro quines transaccions del voltant pesen més.

6. La plataforma i el quadre de comandament.

Abans de cada experiment vaig apuntar al fitxer `configs/registre.yaml` què faria, amb quins criteris el donaria per bo i què esperava que sortís. Cada entrada es va tancar amb una empremta SHA-256 i la tasca `bloc0 verifica` comprova que no s'ha tocat res després.

El treball va acompanyat d'un vídeo on es veu la plataforma funcionant. S'hi pot veure la simulació minut a minut en un directe simulat, la cua d'alertes, la fitxa de cada transacció amb les raons de cada model, el gràfic del moviment de diners, la fitxa d'un compte, la revisió de l'analista i el panell de latència.

## Què cal per fer-ho funcionar

Per reproduir tot el treball cal una targeta gràfica NVIDIA. Jo ho he fet amb un Ryzen 7 5800X, 16 GB de memòria i una RTX 3080. Però per fer anar només la plataforma n'hi ha prou amb un portàtil normal (sense GPU). També cal:

- Windows amb PowerShell. Totes les tasques es llancen amb `tasks.ps1`, que és el mateix que `python -m tfm_aml`.

- Python 3.13 i Git.

- Per entrenar a la GPU, un controlador de NVIDIA compatible amb CUDA 12 o posterior.

- Només per a les variables del Graph Feature Preprocessor, Linux o WSL amb Python 3.11 i la llibreria `libgomp1`. És perquè Snap ML no funciona ni amb Python 3.13 ni a Windows.

- Unes quantes desenes de GB lliures al disc.

Les dades d'IBM no són al repositori perquè no es poden redistribuir. S'han de descarregar de Kaggle (IBM Transactions for Anti Money Laundering) i copiar els fitxers `HI-Small_Trans.csv` i `HI-Small_Patterns.txt` a la carpeta `data/raw`.

## Instal·lació

Des de PowerShell:

```powershell
git clone https://github.com/amunozzar/tfm-antiblanqueig.git
cd tfm-antiblanqueig
py -V:3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-lock.txt
python -m pip install -e . --no-deps
```

Després cal instal·lar PyTorch. Si l'ordinador té GPU:

```powershell
python -m pip install torch==2.14.0 --index-url https://download.pytorch.org/whl/cu126
```

I, si no en té:

```powershell
python -m pip install torch==2.14.0
```

Per comprovar que tot està correcte:

```powershell
.\tasks.ps1 bloc0 entorn
.\tasks.ps1 bloc0 verifica
python -m pytest -q
```

Si s'executa `.\tasks.ps1` sense res més surt la llista de totes les tasques. Totes accepten `--help`. Si a una tasca li falta alguna cosa d'un pas anterior, s'atura i diu què s'ha d'executar abans.

Si es fa des de Windows aconsello desactivar l'edició ràpida (QuickEdit) a les propietats de la consola, ja que si està activada i es fa clic a la finestra, la tasca es queda aturada fins que prems una tecla.

## Fer anar només la plataforma

No cal entrenar cap model. El repositori ja porta els models entrenats, les puntuacions que la plataforma fa servir per comprovar que dona els mateixos resultats que l'avaluació, la configuració i una còpia del quadre que es pot obrir directament.

Només cal posar les dades d'IBM a `data/raw` i preparar la taula de transaccions:

```powershell
.\tasks.ps1 bloc1 tot
```

A partir d'aquí hi ha tres maneres de veure el quadre de comandament.

### 1. Còpia estàtica

És un fitxer HTML amb totes les dades a dins. S'obre amb doble clic en qualsevol navegador actual, sense haver d'instal·lar res:

```
reports/plataforma/quadre_sistema.html
```

En aquesta versió no es pot fer créixer el gràfic del moviment de diners ni obrir transaccions que no tinguin alerta. Les revisions de l'analista només es guarden en aquell navegador.

### 2. Quadre d'una execució acabada

Primer la plataforma processa tot el període de prova, que són 634814 transaccions:

```powershell
.\tasks.ps1 bloc10 sistema
```

Amb GPU triga uns 6 minuts. Sense GPU s'ha d'afegir `--dispositiu cpu` i en un portàtil normal triga uns 21 minuts. Els resultats són els mateixos a la CPU que a la GPU.

Després, ja es pot obrir el quadre tantes vegades com es vulgui:

```powershell
.\tasks.ps1 bloc10 quadre --execucio sistema
```

S'obre sol al navegador a <http://localhost:8050> i es tanca amb Ctrl+C a la consola.

### 3. Plataforma en directe

Aquí es veu la plataforma treballant. Un simulador va escrivint les transaccions de cada minut, el servei les processa i el quadre s'actualitza sol cada segon.

```powershell
.\tasks.ps1 bloc10 directe --velocitat 60
```

Sense GPU:

```powershell
.\tasks.ps1 bloc10 directe --dispositiu cpu --velocitat 10
```

La primera vegada triga uns minuts a arrencar perquè ha de preparar la història dels comptes, però per a les vegades següents ja la té guardada. 

La velocitat es pot canviar des del mateix quadre (1x, 10x, 60x, 600x o "Màxim", que va tan ràpid com pot l'ordinador) i també es pot posar en pausa. 

Mentre la simulació corre no es veuen les etiquetes de blanqueig i quan acaba apareix l'avaluació.

A la CPU, cada minut simulat tarda uns 0.7 segons a processar-se (així que fins a 60x va bé).

Si el port 8050 ja està ocupat, segurament és perquè hi ha un altre quadre obert en una altra consola i s'ha de tancar abans amb Ctrl+C.

### Què es pot fer al quadre

Hi ha una cua d'alertes que es pot filtrar per sistema (el model combinat, l'XGBoost, l'E6, les regles, les alertes comunes als tres models o qualsevol), per format de pagament, per data, per import, per compte, per confiança i per si ja s'ha revisat o no.

Quan obres una alerta surten les puntuacions de cada sistema, el temps que ha tardat a decidir-se, les raons de cada model i un gràfic amb el moviment de diners al voltant de la transacció. 

Si fas clic en una fletxa del gràfic, s'hi afegeixen els moviments d'aquells comptes i el gràfic va creixent.

També hi ha una fitxa per a cada compte, un panell amb la latència de cada etapa i, quan la simulació acaba, l'avaluació dels resultats.

L'analista pot marcar cada alerta com a investigada, dir si és sospitosa o una falsa alarma i deixar-hi una nota. Tot queda guardat en un historial que es pot exportar a CSV, en un fitxer a part que no toca cap resultat.

Amb el teclat, J i K passen d'una alerta a l'altra, I la marca com a investigada i S o F posen el resultat. Amb ? surten totes les dreceres.

## Reproduir tot el treball

Les tasques s'han d'executar en aquest ordre. Recordo que les que entrenen models necessiten GPU.

Dades i anàlisi exploratòria:

```powershell
.\tasks.ps1 bloc1 tot
.\tasks.ps1 bloc2 tot
```

Protocol d'avaluació:

```powershell
.\tasks.ps1 bloc3 tot
.\tasks.ps1 bloc3 esborrany-protocol
.\tasks.ps1 bloc3 descriu-plecs
.\tasks.ps1 bloc3 congela-protocol
.\tasks.ps1 bloc3 referencies
```

Variables:

```powershell
.\tasks.ps1 bloc4 tot
.\tasks.ps1 bloc4 flux
.\tasks.ps1 bloc4 delta
```

Regles i models tabulars:

```powershell
.\tasks.ps1 bloc5 comprova-regles
.\tasks.ps1 bloc5 executa --model e0
.\tasks.ps1 bloc5 executa --model e1
.\tasks.ps1 bloc5 escala --model e2 --llavors 5
.\tasks.ps1 bloc5 escala --model e3 --llavors 5
.\tasks.ps1 bloc5 escala --model e4 --llavors 5
.\tasks.ps1 bloc5 variant --model e4 --variant s6 --llavors 5
.\tasks.ps1 bloc5 calibra
.\tasks.ps1 bloc5 explica
.\tasks.ps1 bloc5 figures
```

Hi ha més variants de l'XGBoost (de `s1` a `s5`) i un informe per a cada pas (de `informe-5a` a `informe-5d` i `decisions-5c`), que són les comparacions que surten a la memòria.

Variables del Graph Feature Preprocessor. Primer, a Windows:

```powershell
.\tasks.ps1 bloc6 gfp-entrada
```

Després, a WSL i des de la carpeta del repositori. Les tres primeres línies només cal fer-les una vegada:

```bash
sudo apt install -y libgomp1
uv venv --python 3.11 ~/venv-gfp
uv pip install --python ~/venv-gfp/bin/python -r requirements-gfp-lock.txt
~/venv-gfp/bin/python scripts/gfp_calcula.py --ordre directe
~/venv-gfp/bin/python scripts/gfp_calcula.py --ordre invers
~/venv-gfp/bin/python scripts/gfp_calcula.py --ordre aleatori
```

I de tornada a Windows:

```powershell
.\tasks.ps1 bloc6 gfp-comprova
.\tasks.ps1 bloc5 variant --model e4 --variant gfp --llavors 5
.\tasks.ps1 bloc6 decisions
.\tasks.ps1 bloc6 informe
```

GraphSAGE (E5):

```powershell
.\tasks.ps1 bloc7 graf
.\tasks.ps1 bloc7 comprova-graf
.\tasks.ps1 bloc7 e5
.\tasks.ps1 bloc7 decisions
.\tasks.ps1 bloc7 informe
```

Multi-GNN (E6), combinacions, errors i cost:

```powershell
.\tasks.ps1 bloc8 ports
.\tasks.ps1 bloc8 comprova
.\tasks.ps1 bloc8 e6
.\tasks.ps1 bloc8 e5b
.\tasks.ps1 bloc8 decisions
.\tasks.ps1 bloc8 informe
.\tasks.ps1 bloc8 ablacions
.\tasks.ps1 bloc8 combina
.\tasks.ps1 bloc8 decisions-8c
.\tasks.ps1 bloc8 informe-8c
.\tasks.ps1 bloc8 errors
.\tasks.ps1 bloc8 cost
```

Explicabilitat:

```powershell
.\tasks.ps1 bloc9 reconstrueix
.\tasks.ps1 bloc9 explica
.\tasks.ps1 bloc9 informe
```

Plataforma:

```powershell
.\tasks.ps1 bloc10 paquet
.\tasks.ps1 bloc10 replica
.\tasks.ps1 bloc10 sistema
```

## Com està organitzat

```
.
├── configs                                   # Configuració i registre de decisions.
│   ├── dades.yaml                            # On són les dades d'IBM i com es llegeixen.
│   ├── entorn.yaml                           # Requisits que comprova bloc0 entorn.
│   ├── gfp.yaml                              # Paràmetres del Graph Feature Preprocessor.
│   ├── microlots.yaml                        # Mida dels microlots de la plataforma.
│   ├── protocol.sha256                       # Empremta del protocol congelat.
│   ├── protocol.yaml                         # Protocol d'avaluació congelat (plecs, llindars i mètriques).
│   ├── registre.yaml                         # Registre de decisions de cada experiment.
│   ├── regles.yaml                           # Regles de la línia base (E0).
│   ├── tipus_canvi.yaml                      # Tipus de canvi a dòlars.
│   └── variables.yaml                        # Especificació de les variables.
├── data                                      # Dades d'entrada i resultats intermedis.
│   ├── processed
│   │   ├── plataforma                        # Models que fa servir la plataforma.
│   │   │   ├── atributs_e6.json              # Normalització dels atributs de l'E6.
│   │   │   ├── calibrador_comb_s6_e6.json    # Calibratge del model combinat.
│   │   │   ├── calibrador_e4_s6.json         # Calibratge de l'XGBoost.
│   │   │   ├── e4_s6.ubj                     # XGBoost (e4_s6).
│   │   │   ├── e6.pt                         # Pesos de l'E6 (Multi-GNN).
│   │   │   └── manifest.json                 # Llista dels models amb les seves empremtes.
│   │   └── protocol                          # Puntuacions guardades de l'E0, l'XGBoost, l'E6 i el combinat.
│   └── raw                                   # Aquí s'hi posen els dos fitxers d'IBM.
├── reports                                   # Taules, figures i informes de cada bloc.
│   └── plataforma                            # Resultat de la plataforma i còpia estàtica del quadre.
│       └── quadre_sistema.html               # Còpia estàtica del quadre.
├── scripts
│   └── gfp_calcula.py                        # Càlcul del Graph Feature Preprocessor a WSL.
├── src
│   └── tfm_aml                               # Codi del projecte.
│       ├── avaluacio                         # Bloc 3: protocol d'avaluació.
│       │   ├── ablacio.py                    # Experiment d'ablació de particions.
│       │   ├── bootstrap.py                  # Bootstrap per clústers.
│       │   ├── congelacio.py                 # Congelació del protocol.
│       │   ├── context.py                    # Dades comunes als experiments.
│       │   ├── esquemes.py                   # Esquemes de partició.
│       │   ├── execucio.py                   # Execució d'un model als tres plecs.
│       │   ├── informe_ablacio.py            # Informe de l'ablació.
│       │   ├── informe_protocol.py           # Informe del protocol.
│       │   ├── metriques.py                  # Mètriques d'avaluació.
│       │   ├── ordenacio.py                  # Mètriques d'ordenació.
│       │   ├── particio.py                   # Particions temporals.
│       │   ├── plecs.py                      # Plecs del protocol.
│       │   └── protocol.py                   # Lectura del protocol.
│       ├── dades                             # Bloc 1: dades.
│       │   ├── ingesta.py                    # Lectura i comprovació del CSV d'IBM.
│       │   ├── tipologies.py                 # Tipologia de cada transacció de blanqueig.
│       │   └── tipus_canvi.py                # Tipus de canvi a dòlars.
│       ├── eda                               # Bloc 2: anàlisi exploratòria.
│       │   ├── artefactes.py                 # Artefactes del simulador.
│       │   ├── camuflatge.py                 # Camuflatge i cribratge de dreceres.
│       │   ├── comu.py                       # Càrrega de la taula i funcions comunes.
│       │   ├── deriva.py                     # Deriva entre períodes.
│       │   ├── etiquetes.py                  # Prevalença i tipologies.
│       │   ├── figures.py                    # Figures de l'anàlisi exploratòria.
│       │   ├── qualitat.py                   # Qualitat de les dades.
│       │   ├── regles.py                     # Primer esborrany de les regles.
│       │   ├── seguiment.py                  # Diagnòstics de seguiment.
│       │   ├── temporal.py                   # Comportament en el temps.
│       │   └── xarxa.py                      # Xarxa de comptes.
│       ├── memoria                           # Figures de la memòria.
│       │   ├── estil.py                      # Estil comú de les figures.
│       │   └── figures_escala.py             # Figures de l'escala de models.
│       ├── models                            # Blocs 5, 7, 8 i 9: models i explicacions.
│       │   ├── analisi_errors.py             # Anàlisi d'errors.
│       │   ├── calibratge.py                 # Calibratge de les probabilitats.
│       │   ├── complements_e6.py             # Ablacions i combinacions de l'E6.
│       │   ├── cost_models.py                # Cost d'entrenar i puntuar.
│       │   ├── decisions.py                  # Decisions de l'escala d'XGBoost.
│       │   ├── decisions_gnn.py              # Decisions de l'E5 i l'E6.
│       │   ├── e4b.py                        # XGBoost amb el Graph Feature Preprocessor.
│       │   ├── e5.py                         # E5 (GraphSAGE).
│       │   ├── e6.py                         # E6 (Multi-GNN).
│       │   ├── escala.py                     # E2, E3 i E4 als tres plecs.
│       │   ├── explicabilitat.py             # SHAP de l'XGBoost.
│       │   ├── explicacions.py               # Explicacions comunes a arbres i GNN.
│       │   ├── gbdt.py                       # XGBoost amb Optuna.
│       │   ├── gnn.py                        # Xarxa de grafs base.
│       │   ├── gnn_multi.py                  # Adaptacions de Multi-GNN.
│       │   ├── graf_temporal.py              # Graf temporal de les GNN.
│       │   ├── linies_base.py                # E0 i E1 als tres plecs.
│       │   ├── logistica.py                  # Regressió logística (E1).
│       │   ├── reconstruccio_gnn.py          # Reentrenament de les GNN per servir-les.
│       │   ├── regles.py                     # Motor de regles (E0).
│       │   └── variants.py                   # Variants de l'escala.
│       ├── plataforma                        # Bloc 10: plataforma i quadre de comandament.
│       │   ├── bd.py                         # Base de dades de la plataforma.
│       │   ├── consultes.py                  # Consultes del quadre.
│       │   ├── directe.py                    # Simulació en directe.
│       │   ├── especificacio.py              # Configuració de la plataforma.
│       │   ├── explicacio.py                 # Explicació de les alertes.
│       │   ├── gnn_flux.py                   # L'E6 en flux.
│       │   ├── injeccio.py                   # Patrons injectats de prova.
│       │   ├── pagina.py                     # Pàgina del quadre (HTML, CSS i JavaScript).
│       │   ├── paquet.py                     # Preparació dels models de la plataforma.
│       │   ├── quadre.py                     # Servidor del quadre i còpia estàtica.
│       │   ├── replica.py                    # Comparació amb l'avaluació fora de línia.
│       │   ├── revisions.py                  # Revisions de l'analista.
│       │   └── sistema.py                    # Processament minut a minut i avaluació.
│       ├── variables                         # Blocs 4 i 6: variables.
│       │   ├── comportament.py               # Comportament recent de cada compte.
│       │   ├── comprovacions.py              # Comprovacions abans de fer la matriu.
│       │   ├── especificacio.py              # Lectura de l'especificació.
│       │   ├── families.py                   # Famílies de variables.
│       │   ├── figures.py                    # Figures de les variables.
│       │   ├── finestres.py                  # Experiment de finestres de temps.
│       │   ├── flux.py                       # Comparació entre lots i flux.
│       │   ├── fuites.py                     # Proves de fuita.
│       │   ├── gfp.py                        # Variables del Graph Feature Preprocessor.
│       │   ├── graf.py                       # Variables del graf de comptes.
│       │   ├── matriu.py                     # Matriu final de variables.
│       │   ├── microlots.py                  # Motor de microlots.
│       │   ├── minimes.py                    # Variables mínimes per a l'ablació.
│       │   ├── ordre_minut.py                # Ordre de les transaccions dins del minut.
│       │   ├── sensibilitat_delta.py         # Mida dels microlots.
│       │   └── transaccionals.py             # Variables de la pròpia transacció.
│       ├── __init__.py
│       ├── __main__.py                       # Permet fer python -m tfm_aml.
│       ├── cli.py                            # Llista de totes les tasques.
│       ├── configuracio.py                   # Rutes del projecte i lectura de la configuració.
│       ├── energia.py                        # Mesura de l'energia amb CodeCarbon.
│       ├── entorn.py                         # Comprovacions de l'entorn (bloc 0).
│       ├── missatges.py                      # Missatges de consola i fitxers de registre.
│       └── registre.py                       # Lectura i comprovació del registre de decisions.
├── tests                                     # Proves (python -m pytest -q).
├── .gitignore                                # Exclou l'entorn, les dades i els fitxers temporals.
├── LICENSE                                   # Llicència MIT.
├── pyproject.toml                            # Paquet i configuració de ruff.
├── README.md                                 # Aquest document.
├── requirements-gfp-lock.txt                 # Versions exactes per a WSL.
├── requirements-gfp.txt                      # Dependències del Graph Feature Preprocessor.
├── requirements-gnn.txt                      # Dependències de les xarxes de grafs.
├── requirements-lock.txt                     # Versions exactes de les dependències.
├── requirements.txt                          # Dependències.
└── tasks.ps1                                 # Per llançar les tasques des de PowerShell.
```

A més, cada carpeta de `src/tfm_aml` té un fitxer `tasques.py` amb les tasques del bloc i un `__init__.py`. A `reports` cada bloc hi deixa les seves taules i figures en una carpeta amb el seu nom i a `tests` hi ha una prova per a cada part del codi. Les proves que acaben en `_reals` necessiten les dades d'IBM i, si no hi són, se salten.