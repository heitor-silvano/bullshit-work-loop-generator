# Bullshit AI Work Loop Generator (BS)

A terminal application (TUI/CLI) that simulates modern agentic AI coding tools (Claude Code, Cursor Agent, Devin, Aider) in an endless loop of over-engineering, breaking tests, apologizing/remediating, and reverting back to square one while burning tokens.

## Preview
https://github.com/user-attachments/assets/ccb568a9-6e18-4be9-afa7-01c4fcbf3e96

## 🚀 Como Instalar Globalmente (Rodar fora da pasta)

Para rodar `bs start` a partir de qualquer terminal ou diretório:

### Opção 1: Script de Instalação Automática (Recomendado)
```bash
./install.sh
```
Isso cria o executável `bs` no seu `~/.local/bin/` (já presente no seu `$PATH`).

Para desinstalar futuramente:
```bash
./uninstall.sh
```

### Opção 2: Python / uv / pip
```bash
uv tool install --editable .
# ou
pip install -e .
```

---

## 💻 Como Usar

### Modo Padrão / Irônico (Outputs Jocosos e Sátiras de IA)
```bash
bs start
# ou explicitamente:
bs start --ironic
bs start -i
```

### Modo Sério (Outputs Corporativos Enterprise)
Para parecer que uma ferramenta legítima de refatoração contínua de código, auditoria de invariantes e validação de AST está rodando na sua tela:
```bash
bs start --serious
bs start -s
```

### Outras Opções e Flags
```bash
# Ajustar a velocidade da animação (slow, normal, fast, turbo)
bs start -s --speed fast

# Parar automaticamente após N ciclos (0 = loop infinito)
bs start -i --max-cycles 3

# Rodar um cenário específico
bs start -i --scenario is-even-loop
bs start -s --scenario simd-parity-optimization

# Ajuda
bs --help
bs start --help
```
