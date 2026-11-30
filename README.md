# Replication Package: Multimodal Observability in Chaos Engineering — Evaluating Root-Cause Diagnosis and Overhead in Microservices

Este repositório contém o Pacote de Replicação (*Replication Package*) completo, auditável e aberto do experimento fatorial controlado, estruturado no padrão **ACM (`acmart` / `sigconf`)** e alinhado às diretrizes de **Open Science & Empirical Standards da ACM/IEEE**.

> **Título do Artigo:** Multimodal Observability in Chaos Engineering: Evaluating Root-Cause Diagnosis and Overhead in Microservices  
> **Autores:** Fagner Silva, Jackson Raniel, Vinícius Cardoso Garcia  
> **Instituições:** Centro de Informática - UFPE | Universidade de Pernambuco (UPE)  

---

## 📁 Estrutura do Repositório

```text
.
├── data/                                               # Datasets empíricos brutos e logs de auditoria
│   ├── scenario1_workload_baseline.csv                 # Cenário 1: Consumo basal de CPU/RAM sem telemetria (N = 30, Δt = 16s)
│   ├── scenario2_overhead_panoptes.csv                 # Cenário 2: Consumo de CPU/RAM com stack PANOPTES (N = 30, Δt = 16s)
│   ├── scenario3_diagnostic_trials.csv                 # Cenário 3: Diagnóstico RCA via CLI nativo do K8s (N = 30, SEED = 42)
│   ├── scenario3_diagnostic_trials_stratified.csv      # Cenário 3-Strat: Replicação independente via CLI nativo (N = 30, SEED = 42)
│   ├── scenario4_diagnostic_trials.csv                 # Cenário 4a: Diagnóstico RCA monomodal via Tracing (N = 30, SEED = 42)
│   ├── scenario4b_optimized_trials.csv                 # Cenário 4b: Diagnóstico RCA multimodal PANOPTES (N = 30, SEED = 42)
│   └── scenario4b_evidence_audit.jsonl                 # Trilha de auditoria JSONL por rodada no Cenário 4b (N = 30 registros)
├── docs/
│   └── adr/                                            # Registros de Decisão Arquitetural e Metodológica (MADR 0001 a 0006)
├── figures/                                            # Figuras e diagramas do artigo (sem títulos internos)
│   ├── fig-chaos-obs-arch.tex                          # Diagrama arquitetural em TikZ (Closed-Loop Chaos-Observability)
│   ├── kaplan_meier_survival_curve.png                 # Curvas de sobrevivência de Kaplan-Meier P(T > t) (RQ01)
│   ├── final_accuracy_comparison.png                   # Comparação global de acurácia diagnóstica (RQ02)
│   ├── final_mttdiag_comparison.png                    # Boxplot comparativo de latência diagnóstica MTTDiag (RQ01)
│   ├── scenario2_cpu_overhead.png                      # Distribuição de consumo de CPU entre Cenários 1 e 2 (RQ03)
│   ├── scenario2_memory_overhead.png                   # Distribuição de consumo de Memória RAM entre Cenários 1 e 2 (RQ03)
│   ├── scenario3_outcomes.png                          # Proporção de desfechos diagnósticos no baseline CLI (RQ01/RQ02)
│   └── scenarios_3_4_mttdiag_comparison.png            # Comparação pareada de MTTDiag entre Cenários 3 e 4b
├── scripts/                                            # Automação de provisionamento, execução experimental e gráficos
│   ├── run_k3d_scenario01.sh                           # Provisiona cluster K3d/K3s para Cenários 1 e 3 (2 vCPU / 4 GiB por nó)
│   ├── run_k3d_scenario02.sh                           # Provisiona cluster K3d/K3s para Cenários 2, 4a e 4b (2 vCPU / 4 GiB por nó)
│   ├── deploy-vanilla.yml                              # Playbook Ansible para Cenários 1 e 3 (Vanilla K8s + OTel Demo + Chaos Mesh)
│   ├── deploy-panoptes.yml                             # Playbook Ansible para Cenários 2, 4a e 4b (Stack PANOPTES + Chaos Mesh)
│   ├── check-panoptes-health.sh                        # Verificação de prontidão (pre-flight check) dos microsserviços e coletores
│   ├── run-scenario1-baseline.py                       # Coleta de consumo basal de CPU/RAM no Cenário 1 (Δt = 16s)
│   ├── run-scenario2-overhead.py                       # Coleta de overhead de instrumentação no Cenário 2 (Δt = 16s)
│   ├── run-scenario3-trials.py                         # Orquestrador RCA via CLI nativo do Kubernetes — Cenário 3 (N = 30)
│   ├── run-scenario3-stratified-trials.py              # Orquestrador RCA replicado via CLI nativo — Cenário 3-Strat (N = 30)
│   ├── run-scenario4-trials.py                         # Orquestrador RCA monomodal de Tracing — Cenário 4a (N = 30)
│   ├── run-scenario4-optimized-trials.py               # Orquestrador RCA multimodal correlacionado PANOPTES — Cenário 4b (N = 30)
│   └── analyze_multimodal_observability.py             # Inferência estatística não-paramétrica (RQ01–RQ03) e geração dos gráficos
├── acm/                                                # Versão do artigo no formato ACM (sigconf)
│   ├── sigconf.tex                                     # Documento principal LaTeX (template ACM sigconf)
│   ├── references.bib                                  # Base bibliográfica BibTeX
│   ├── sections/                                       # Código-fonte LaTeX modularizado por seções (01 a 07)
│   ├── tables/                                         # Tabelas LaTeX modulares
│   └── output/                                         # PDF compilado e artefatos auxiliares
├── emse/                                               # Diretório reservado para submissão à EMSE (Springer)
├── jss/                                                # Diretório reservado para submissão ao JSS (Elsevier)
├── LICENSE                                             # Licença MIT do pacote de replicação
└── README.md                                           # Documentação detalhada do pacote de replicação
```

---

## ⚙️ Automação e Reprodução Experimental (`scripts/`)

Para atender integralmente aos padrões de **Ciência Aberta (Open Science & Empirical Standards da ACM/IEEE)**, todo o pipeline experimental — desde o provisionamento do cluster Kubernetes com paridade estrita de hardware até a execução dos cenários do experimento controlado em duas fases e a geração dos testes estatísticos e gráficos do artigo — foi automatizado no diretório `scripts/`.

### 1. Provisionamento do Ambiente (`run_k3d_scenario01.sh` & `run_k3d_scenario02.sh`)

O ambiente experimental utiliza clusters Kubernetes multi-nós (`K3d/K3s v1.34.5`) com cotas estritas de hardware via Linux `cgroups` ($2.0\,\text{vCPUs}$ e $4096\,\text{MiB}$ de RAM por nó, totalizando $12\,\text{GiB}$ no cluster, conforme **ADR-0006**), executando o benchmark poliglota **CNCF OpenTelemetry Astronomy Shop (`v3.1.0`)** e o motor de Engenharia de Caos **Chaos Mesh (`v2.6.3`)**.

```bash
# --- AMBIENTE VANILLA KUBERNETES (OMM Nível 2 — Cenários 1 e 3) ---
bash scripts/run_k3d_scenario01.sh
ansible-playbook -i inventory.ini scripts/deploy-vanilla.yml

# --- AMBIENTE PANOPTES MULTIMODAL (OMM Níveis 3 e 4 — Cenários 2, 4a e 4b) ---
bash scripts/run_k3d_scenario02.sh
ansible-playbook -i inventory.ini scripts/deploy-panoptes.yml
bash scripts/check-panoptes-health.sh
```

---

### 2. Geração dos Dados Empíricos (`run-scenario1` a `run-scenario4b`)

Nas campanhas de estado estável (Cenários 1 e 2), os scripts coletam amostras espaçadas por $\Delta t = 16\,\text{s}$ (superando a janela de *scraping* de $15\,\text{s}$ do K3s `metrics-server` para eliminar pseudorreplicação temporal, conforme **ADR-0003**). Nas campanhas sob injeção de caos (Cenários 3, 3-Strat, 4a e 4b), todos os orquestradores utilizam a mesma semente determinística (`RANDOM_SEED = 42`, **ADR-0001**), garantindo o pareamento exato das $N = 30$ rodadas entre as classes `network-delay` ($n=10$), `pod-kill` ($n=9\text{--}10$) e `cpu-stress` ($n=10\text{--}11$) sobre o *pool* crítico $\mathcal{P}_{\text{target}} = \{\text{cart}, \text{currency}, \text{payment}, \text{shipping}\}$.

```bash
# Cenário 1: Coleta de baseline de recursos sem telemetria (OMM Nível 2)
python3 scripts/run-scenario1-baseline.py

# Cenário 2: Coleta de overhead da stack PANOPTES (RQ03)
python3 scripts/run-scenario2-overhead.py

# Cenário 3 e 3-Strat: Diagnóstico RCA via CLI nativo (kubectl get/logs/top — OMM Nível 2)
python3 scripts/run-scenario3-trials.py
python3 scripts/run-scenario3-stratified-trials.py

# Cenário 4a: Diagnóstico RCA monomodal via Tracing Distribuído (OMM Nível 3)
python3 scripts/run-scenario4-trials.py

# Cenário 4b: Diagnóstico RCA multimodal correlacionado PANOPTES (OMM Nível 4)
python3 scripts/run-scenario4-optimized-trials.py
```

---

### 3. Análise Estatística e Geração dos Gráficos (`analyze_multimodal_observability.py`)

Para reproduzir todos os testes de hipótese não-paramétricos reportados no artigo (Shapiro-Wilk, Mann-Whitney $U$, Wilcoxon Pareado, Tamanho de Efeito Vargha-Delaney $\hat{A}_{12}$, Delta de Cliff $\delta$, Curvas de Sobrevivência de Kaplan-Meier com teste Log-Rank $\chi^2$, Exato de Fisher, Pareado de McNemar e Teste de Overhead contra $\theta = 15\%$) e regerar as figuras do artigo (`300 DPI`, sem títulos internos) diretamente a partir dos CSVs em `data/`:

```bash
# Requer Python 3.8+ com numpy, scipy e matplotlib
python3 scripts/analyze_multimodal_observability.py
```

---

### 4. Fluxo Metodológico e Experimento Controlado em Duas Fases

O pipeline automatizado pelos scripts espelha com rigor o experimento controlado em duas fases descrito nas Seções 3, 4 e 5 do artigo:

```text
      [ Experimento Controlado em Duas Fases (Wohlin et al. / GQM) ]
                                        │
         ┌──────────────────────────────┴──────────────────────────────┐
         ▼ (Arquitetura Vanilla K8s — OMM L2)                          ▼ (Arquitetura PANOPTES — OMM L3/L4)
  [ run_k3d_scenario01.sh + deploy-vanilla.yml ]               [ run_k3d_scenario02.sh + deploy-panoptes.yml ]
         │                                                             │
         ├──► Estado Estável (Sem Caos, N = 30, Δt = 16s):             ├──► Estado Estável (Sem Caos, N = 30, Δt = 16s):
         │    [ run-scenario1-baseline.py ]                            │    [ run-scenario2-overhead.py ]
         │    └──► data/scenario1_workload_baseline.csv                │    └──► data/scenario2_overhead_panoptes.csv (RQ03)
         │                                                             │
         ▼ Estado de Caos (N = 30 Pareados, SEED = 42)                 ▼ Estado de Caos (N = 30 Pareados, SEED = 42)
  [ Cenário 3 & 3-Strat: CLI Nativo RCA ]                      [ Cenário 4a (Monomodal L3) vs. 4b (Multimodal L4) ]
    ├── run-scenario3-trials.py (Acc = 20.0%)                    ├── run-scenario4-trials.py (Acc = 0.0% — Span Bias)
    └── run-scenario3-stratified-trials.py (Acc = 23.3%)         └── run-scenario4-optimized-trials.py (Acc = 83.3%)
         │                                                             │
         └──────────────────────────────┬──────────────────────────────┘
                                        ▼
                  [ scripts/analyze_multimodal_observability.py ]
                  ├──► RQ01: Mann-Whitney U, Wilcoxon Pareado, Â_12, Cliff's δ, Log-Rank χ²
                  ├──► RQ02: Exato de Fisher, Pareado de McNemar (Mitigação do Cascading Span Bias)
                  ├──► RQ03: Teste de Overhead Proporcional de CPU (< θ = 15%)
                  ├──► figures/kaplan_meier_survival_curve.png
                  └──► figures/final_accuracy_comparison.png
```

---

## 📊 Mapeamento e Aderência Metodológica (Questões de Pesquisa RQ01–RQ03)

| Questão de Pesquisa (RQ) | Métrica / Regime Avaliado | Baseline CLI (Cenário 3 / 3-Strat — OMM L2) | Tracing Monomodal (Cenário 4a — OMM L3) | PANOPTES Multimodal (Cenário 4b — OMM L4) | Teste Estatístico / Evidência | Arquivo Correspondente |
|---|---|---|---|---|---|---|
| **RQ01 — Eficiência Diagnóstica ($MTTDiag$)** | Mediana de $MTTDiag$ ($\text{IQR}$) e Média $\pm\text{DP}$ ($N=30$) | Med **$300.00\text{ s}$** ($\text{IQR}=0.0\text{ s}$) / Média $242.42 \pm 117.18\text{ s}$ | Med **$18.66\text{ s}$** ($100\%$ falsos-positivos a montante) | Med **$17.27\text{ s}$** ($\text{IQR}=17.08\text{ s}$) / Média **$54.52 \pm 98.41\text{ s}$** ($-94.24\%$) | Wilcoxon $W = 27.0, p = 3.06 \times 10^{-5}$; Mann-Whitney $U = 165.0, p = 4.55 \times 10^{-6}$; $\hat{A}_{12} = 0.817$ | `data/scenario3_diagnostic_trials.csv` & `data/scenario4b_optimized_trials.csv` |
| **RQ01 — Análise de Sobrevivência** | Convergência temporal $P(T > t)$ até $T_{\text{max}} = 300\text{ s}$ | $80.0\%$ censurados à direita ($24/30$ sem diagnóstico) | $0\%$ diagnósticos corretos verificados | $83.3\%$ resolvidos até $37.7\text{ s}$ ($4/30$ censurados) | Kaplan-Meier Log-Rank $\chi^2 = 23.36, p = 1.34 \times 10^{-6}$ | `figures/kaplan_meier_survival_curve.png` |
| **RQ02 — Acurácia Global de Causa-Raiz ($Acc$)** | Taxa de acerto exato sobre o microsserviço alvo ($N=30$) | **$6/30$ ($20.00\%$)** em S3 / **$7/30$ ($23.33\%$)** em S3-Strat | **$0/30$ ($0.00\%$)** (*Cascading Span Bias* no ingresso) | **$25/30$ ($83.33\%$)** ($1$ erro, $4$ *timeouts*) | Exato de Fisher $\text{OR} = 20.00, p = 7.74 \times 10^{-7}$; McNemar $p = 7.83 \times 10^{-5}$ | `data/scenario4_diagnostic_trials.csv` & `data/scenario4b_optimized_trials.csv` |
| **RQ02 — Acurácia Estratificada por Falha** | `cpu-stress` ($n=11$), `pod-kill` ($n=9$), `network-delay` ($n=10$) | `cpu`: $0.0\%$ \| `kill`: $33.3\%$ \| `net`: $30.0\%$ | `cpu`: $0.0\%$ \| `kill`: $0.0\%$ \| `net`: $0.0\%$ | `cpu`: **$100.0\%$** ($17.26\text{ s}$) \| `kill`: **$100.0\%$** ($3.16\text{ s}$) \| `net`: **$50.0\%$** ($37.70\text{ s}$) | $\hat{A}_{12} = 1.000$ (`cpu`), $\hat{A}_{12} = 0.852$ (`kill`), $\hat{A}_{12} = 0.590$ (`net`) | `tables/tbl-stratified-fault-results.tex` |
| **RQ03 — Overhead de Instrumentação ($N=30, \Delta t=16\text{s}$)** | Consumo de CPU e Memória RAM em Estado Estável | S1 Base ($R_{\text{S1}}$): **$749.9 \pm 66.5\text{ mCPU}$** / **$2193.1 \pm 24.4\text{ MiB}$** | — | S2 Obs ($R_{\text{obs}}$): **$189.5 \pm 43.5\text{ mCPU}$** ($9.51\% \pm 2.14\%$ de $R_{\text{work}}^{\text{CPU}}$) / **$3235.7\text{ MiB}$** | Teste Unilateral contra teto $\theta = 15\%$: $p = 6.52 \times 10^{-9}$ | `data/scenario1_workload_baseline.csv` & `data/scenario2_overhead_panoptes.csv` |

---

## 📜 Licença

Os artefatos deste pacote de replicação são distribuídos sob a licença **MIT License**, permitindo sua reutilização livre, reprodutibilidade experimental e auditabilidade acadêmica.
