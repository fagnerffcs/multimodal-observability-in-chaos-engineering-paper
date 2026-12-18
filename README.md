# Replication Package: Multimodal Observability in Chaos Engineering — Evaluating Root-Cause Diagnosis and Overhead in Microservices

Este repositório contém o Pacote de Replicação (*Replication Package*) completo, auditável e aberto do experimento fatorial controlado, estruturado no padrão **ACM (`acmart` / `sigconf`)** e alinhado às diretrizes de **Open Science & Empirical Standards da ACM/IEEE**.

> **Título do Artigo:** Multimodal Observability in Chaos Engineering: Evaluating Root-Cause Diagnosis and Overhead in Microservices  
> **Autores:** Fagner Silva, Jackson Raniel, Vinícius Cardoso Garcia  
> **Instituições:** Centro de Informática - UFPE | Universidade de Pernambuco (UPE)  

---

## 📁 Estrutura do Repositório

```text
.
├── data/                                               # Datasets empíricos brutos, ablações e campanha confirmatória
│   ├── scenario1_workload_baseline.csv                 # Cenário 1: Baseline CPU/RAM sem telemetria (N = 30, Δt = 16s)
│   ├── scenario2_overhead_panoptes.csv                 # Cenário 2: Overhead primário com Beyla passivo (N = 30, Δt = 16s)
│   ├── scenario3_*.csv                                 # Cenário 3 (Log-Only, S3-Strat, S3-Top corrigido top→logs e *_logfirst, SEED=42/43)
│   ├── scenario4*.csv / *.jsonl                        # Cenários 4a (T_span), 4a' (T_self), 4b (PANOPTES, SEED=42/43) e 4c (Uncorrelated)
│   ├── replications/                                   # Replicações independentes de overhead (k = 5, enable_beyla=false vs. legado)
│   ├── s1_aligned_rerun/ & s2_aligned_*/               # Reexecuções alinhadas S1/S2 isolando Beyla (ADR-0010)
│   ├── power_analysis/                                 # Análise de poder binomial exata a priori (ADR-0009)
│   ├── confirmatory/                                   # Campanha confirmatória pré-registrada (SEED=44–58, 480 pares: 450 falhas + 30 no-fault)
│   ├── openloop_overhead/                              # Benchmark open-loop Poisson (2/5/10 req/s, k=3/política: 100%, head_10pct, tail)
│   ├── polling_sensitivity/                            # Sensibilidade de cadência de polling {2, 4, 8}s (SEED=59, 36 pares)
│   └── s3plus_validation/                              # Comparador nativo fortalecido S3-Plus vs. 4b (SEED=59–60, 64 pares)
├── docs/
│   └── adr/                                            # Registros de Decisão Arquitetural e Metodológica (MADR 0001 a 0011)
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
├── acm/                                                # Versão do artigo no formato ACM (sigconf) — atualizada (ADR-0001 a 0011)
│   ├── sigconf.tex                                     # Documento principal LaTeX (template ACM sigconf)
│   ├── references.bib                                  # Base bibliográfica BibTeX
│   ├── sections/                                       # Código-fonte LaTeX modularizado por seções (01 a 07)
│   ├── tables/                                         # Tabelas LaTeX modulares
│   └── output/                                         # PDF compilado e artefatos auxiliares
├── emse/                                               # Versão de periódico para EMSE (Springer `sn-jnl`) — atualizada (ADR-0001 a 0011)
├── jss/                                                # Versão de periódico para JSS (Elsevier `elsarticle`) — atualizada (ADR-0001 a 0011)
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

| Questão de Pesquisa (RQ) | Fase / Regime Avaliado | Baseline Nativo (`S3` / `S3-Top` / `S3-Plus`) | Tracing Monomodal (`4a` / `4a'`) | PANOPTES (`4b` / `4c`) | Teste Estatístico / Evidência | Diretório / Arquivo |
|---|---|---|---|---|---|---|
| **RQ01 — Eficiência ($MTTDiag$, Piloto)** | `SEED=42` ($N=30$, exploratório) | `S3`: RMST `242.42 s` \| `S3-Top` (`top→logs`): RMST `84.36 s` (med `26.47 s`) | `4a`: `18.66 s` TTFA (`0%` Acc) \| `4a'`: RMST `203.07 s` | `4b`: RMST **`63.20 s`** (med **`17.27 s`**) \| `4c`: RMST `59.32 s` | `4b vs. S3`: Log-Rank $p = 1.34 \times 10^{-6}$; `4b vs. S3-Top`: Log-Rank $p = 0.249$ ($N=30$) | `data/scenario3_kubectl_top_trials.csv` & `data/scenario4b_optimized_trials.csv` |
| **RQ01 — Confirmatório P2 ($MTTDiag$)** | **`SEED=44–58` ($n=450$ pares, ADR-0009)** | `S3-Top`: RMST `86.94 s` (med `26.17 s`) | — | `4b`: RMST **`24.45 s`** (med **`16.79 s`**), $\Delta = -62.48\,\text{s}$ | Wilcoxon $W=22{,}799$, **Holm $p = 3.55 \times 10^{-22}$** (Confirmado) | `data/confirmatory/` |
| **RQ02 — Acurácia e Ablações (Piloto)** | `SEED=42` / `SEED=43` ($N=30$ cada) | `S3`: `20.0%` \| `S3-Top`: **`76.7%`** (`42`), **`73.3%`** (`43`) (`100%` CPU/Kill, `0/15` gRPC) | `4a`: `0.0%` \| `4a'` ($T_{\text{self}}$): **`40.0%`** (`12/30`) | `4b`: **`83.3%`** (`42`), **`80.0%`** (`43`) \| `4c`: **`86.7%`** ($p=1.0$ vs. `4b`) | `4b vs. 4a'`: McNemar $p = 9.77 \times 10^{-4}$; `4b vs. S3-Top`: $p = 0.727$ ($N=30$) | `data/scenario4a_selftime_trials.csv` & `data/scenario4c_uncorrelated_trials.csv` |
| **RQ02 — Confirmatório P1 & FPR** | **`SEED=44–58` ($450$ falhas + $30$ `no-fault`)** | `S3-Top`: `network-delay` `23.81%` (`0/111` gRPC); Global `74.22%`; `no-fault` FPR `16.67%` | — | `4b`: `network-delay` **`90.48%`** (`97/111` = **`87.39%`** gRPC); Global **`95.33%`**; FPR `23.33%` | P1 McNemar ($98/0$): **Holm $p = 1.26 \times 10^{-29}$** (Confirmado); FPR $p = 0.688$ | `data/confirmatory/` |
| **RQ02 — Robustez (ADR-0011)** | Polling `{2,4,8}s` (`36` pares) & `S3-Plus` (`64` pares) | `S3-Top` `{2,4,8}s`: `75.0%` \| `S3-Plus`: Global `75.00%`, gRPC `0.00%` (`0/15`) | — | `4b` `{2,4,8}s`: **`83.3–91.7%`** \| vs. `S3-Plus`: Global **`95.00%`**, gRPC **`86.67%`** | `S3-Plus` McNemar $p = 0.0018$ (global) / $p = 0.00024$ (gRPC); `0` events/RAM hits | `data/polling_sensitivity/` & `data/s3plus_validation/` |
| **RQ03 — Overhead & *Open-Loop* (ADR-0010/0011)** | $k=5$ clusters (sem Beyla) + *Open-Loop* `2/5/10 req/s` ($k=3$/política) | S1 *Open-Loop* (`10 req/s`): `264.3 mCPU`, `p95=24.8 ms` (`0/3` cont.) | — | Core `S2` ($k=5$, sem Beyla): **`101.2 mCPU`** (`10.46%` work) / **`1,641 MiB`** (**`20.03%`** de `8 GiB`); Beyla: `+1.09–1.18 GiB` | *Open-Loop* `10 req/s`: contenção bimodal em `5/9` deployments mesmo com `head_10pct` e `tail` → exige *node pools* dedicados | `data/replications/` & `data/openloop_overhead/` |

---

## 📜 Licença

Os artefatos deste pacote de replicação são distribuídos sob a licença **MIT License**, permitindo sua reutilização livre, reprodutibilidade experimental e auditabilidade acadêmica.
