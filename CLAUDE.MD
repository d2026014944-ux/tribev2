# CLAUDE.MD — Disciplina de Modelagem e Deploy (Akita Way)

Este documento define o **contrato de engenharia** para qualquer mudança no TRIBE v2.
A regra principal é: **Disciplina > Intuição**.

## 1) Fundação e Estrutura

### Perguntas-guia (respondidas para este projeto)
- **O sistema é linear?** Não. O modelo principal é um Transformer multimodal com não linearidades.
- **É invariante no tempo?** Não estritamente. A inferência usa janelas temporais e estados dependentes da sequência de entrada.
- **Entradas `u(t)` e saídas `y(t)`?**
  - `u(t)`: eventos multimodais temporais (texto/áudio/vídeo).
  - `y(t)`: predições de atividade fMRI por vértice cortical (`preds`: `(n_timesteps, n_vertices)`).
- **Condições iniciais?** Estado do modelo carregado via checkpoint (`best.ckpt`) e configuração `config.yaml`.
- **Objetivo final?**
  - Primário: **inferência robusta** e reproduzível para deploy.
  - Secundário: treinamento/experimentos reprodutíveis.

### Stack definida
- **Inferência:** Python 3.10+, PyTorch, NumPy, Hugging Face Hub.
- **Empacotamento/deploy:** `pyproject.toml`, Docker (container isolado), CI com GitHub Actions.
- **Testes:** `pytest` para smoke-tests de estrutura e deploy.

### Arquitetura de alto nível
- **Planta (Plant):** pipeline de extração + preparação de eventos multimodais.
- **Controlador (Controller):** encoder multimodal/fMRI (`FmriEncoder`) e wrapper (`TribeModel`) para predição.
- **Contrato:** módulos independentes com integração por DataFrame/eventos e tensores padronizados.

## 2) Modelagem e TDD

### Regra de ouro
Nenhuma alteração de lógica crítica entra sem teste automatizado correspondente.

### Estratégia aplicada neste repositório
1. Definir testes de pré-deploy (estrutura e comandos críticos).
2. Implementar artefatos de deploy (Docker, CI, documentação).
3. Executar checks automatizados.

## 3) Segurança e Isolamento (AI-Jail)

- Toda execução de dependências pesadas deve ocorrer em container.
- O deploy padrão do projeto é orientado a Docker para isolamento de ambiente.
- Scripts de CI devem ser deterministicamente reproduzíveis.

## 4) Refatoração Multisserviço (Planta vs Controlador)

- **Planta:** ingestão e transformação de dados multimodais.
- **Controlador:** rede neural e cabeças de predição.
- Mudanças em formato de evento/tensor exigem testes de integração explícitos.

## 5) Checklist obrigatório antes de deploy

1. `python -m compileall tribev2`
2. `pytest`
3. Build local de imagem Docker (`docker build -t tribev2:local .`)
4. Verificar documentação de execução de inferência no README.

