# 🔒 NEXUS CORE SYSTEM
### *Retro Sci-Fi Terminal Encryption System*

---
"The Company Owns Your Data. Forever."

![Static Badge](https://img.shields.io/badge/version-1.8.7-brightgreen)
![Static Badge](https://img.shields.io/badge/python-3.6%2B-blue)
![Static Badge](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20|%20Linux%20|%20macOS-lightgrey)
![Static Badge](https://img.shields.io/badge/cryptography-Fernet-ff69b4)

<img width="640" height="284" alt="nexus_core" src="https://github.com/user-attachments/assets/d6fb9ada-fa83-4879-b286-cb4fc373de32" />

---
## 🎭 *"Don't trust backups. Trust Nexus Core."*

**NEXUS CORE** não é apenas um sistema de criptografia.  
É um terminal corporativo distópico que transforma o gerenciamento de arquivos em uma experiência imersiva.

Inspirado nos mainframes dos anos 80/90 e na estética cyberpunk, cada sessão simula um ambiente de alta segurança da fictícia Nexus Core Company.

Seus arquivos não são apenas protegidos — eles são ativos da Company.  
E a Company nunca dorme.

---

# ✨ CARACTERÍSTICAS

| Categoria | Descrição |
|-----------|-----------|
| 🔐 **Criptografia** | AES-128 via Fernet + PBKDF2 (200.000 iterações) |
| 📂 **Compartimentos** | `critical/` (criptografado) e `public/` (geral) |
| 🤖 **Imersão Total** | Efeitos glitch, loading dramático, MOTD temático e logs corporativos |
| 🛡️ **Lockdown Automático** | Criptografa tudo ao sair ou após 5 minutos de inatividade |
| 📦 **Backup de Emergência** | Gera arquivos `.zip.nc` criptografados em `.backup/` |
| 📥 **Processamento Inteligente** | Organiza `incoming/` por tipo: docs, assets, data, misc |
| 📊 **Logs Integrados** | Auditoria completa em `config/system.log` |

---

# 🚀 Instalação

## 📦 Baixe a versão mais recente (Recomendado)

Acesse a página oficial de releases:

👉 https://github.com/ochoa-wuw/nexus_core_system/releases/latest

Ou baixe diretamente o arquivo ZIP da versão mais recente:

👉 https://github.com/ochoa-wuw/nexus_core_system/releases/latest/download/nexus_core_system.zip

Após baixar:

1. Extraia o arquivo `.zip`
2. Abra a pasta do projeto
3. Instale a dependência:

```bash
pip install cryptography
```

4. Execute o sistema:

```bash
python main.py
```

---

## 🧪 Método Alternativo (Para Desenvolvedores)

Clone o repositório completo:

```bash
git clone https://github.com/ochoa-wuw/nexus_core_system.git
cd nexus_core_system
```

---

# 🧠 Primeiro Acesso (Boot Sequence)

Ao executar pela primeira vez, o sistema:

- Verifica integridade da memória  
- Cria a estrutura de diretórios:

```
├── critical/           # Dados protegidos (criptografados em repouso)
│   ├── docs/           # Documentos (.pdf, .txt, .md...)
│   ├── assets/         # Imagens (.jpg, .png, .gif...)
│   ├── data/           # Planilhas (.csv, .xlsx, .json...)
│   └── misc/           # Outros formatos
├── incoming/           # Depósito temporário (ponto de entrada)
├── public/             # Arquivos não sensíveis
├── .backup/            # Backups criptografados
└── config/             # Autenticação e logs
```

- Solicita cadastro (usuário + senha mínima de 6 caracteres)  
- Gera `config/salt.bin` (salt único da instalação)

---

# 🕹️ Comandos do Terminal

Após login:

```
STATUS: ONLINE   | ASSETS PROTEGIDOS: 42   | BACKUPS: 3
════════════════════════════════════════════
COMANDOS:
  critical   → Abrir compartimento protegido
  public     → Arquivos públicos
  process    → Organizar + criptografar incoming/
  backup     → Backup de emergência
  lock       → Lockdown manual
  verify     → Verificar chave
  logs       → Registro do sistema
  info       → Sobre o sistema
  exit       → Sair
════════════════════════════════════════════
>>
```

---

## 📖 Detalhamento dos Comandos

### 🔐 `critical` / `public`
Lista arquivos descriptografados e permite visualização.

### 📥 `process`
Move arquivos de `incoming/` para `critical/` e criptografa automaticamente.

### 📦 `backup`
Gera ZIP de `critical/` e criptografa em `.backup/`.

### 🛡️ `lock`
Lockdown imediato (confirmação obrigatória digitando `LOCKDOWN`).

### 🔎 `verify`
Testa se a chave atual consegue descriptografar um `.nc`.

### 📊 `logs`
Mostra as últimas 20 linhas do log do sistema.

---

# 🔐 Arquitetura de Segurança (Deep Dive)

## 1️⃣ Derivação de Chave — PBKDF2-HMAC-SHA256

- Senha + salt único  
- 200.000 iterações  
- Gera chave de 32 bytes  

Arquivo de salt:

```
config/salt.bin
```

---

## 2️⃣ Criptografia Simétrica — Fernet

- AES-128 (CBC + PKCS7 padding + HMAC)  
- Conteúdo e nome do arquivo criptografados separadamente  
- Nome original → criptografado → base64 → `.nc`

---

## 3️⃣ Armazenamento de Credenciais

- Hash PBKDF2 + salt  
- Armazenado em `config/auth.dat` (pickle)  
- Nenhuma senha em texto puro  

---

## 4️⃣ Lockdown Automático

```python
SESSION_TIMEOUT = 300  # segundos
```

- `signal.SIGINT` + `atexit` garantem criptografia mesmo com CTRL+C  

---

# ⚠️ Limitações Conhecidas (Ou Features?)

- 📏 **Nomes longos:** criptografia em base64 pode exceder limites do sistema.  
- 🧠 **Memória volátil:** strings de senha podem permanecer na RAM (limitação do Python).  
- ❌ **Sem recuperação de senha:** perdeu a senha? Perdeu os assets. A Company não negocia.

---

# 🛠️ Personalização

Arquivo:

```
config/settings.json
```

Exemplo:

```json
{
    "theme": "old"
}
```

Estrutura preparada para múltiplos temas futuros.

### 📢 MOTD (Message of the Day)

Edite a variável `MOTD_LIST` no código para adicionar novas mensagens corporativas.

---

# 🧪 Testado em

- Windows 10/11 (CMD, PowerShell, Terminal)  
- Ubuntu 22.04  
- Fedora  
- macOS Monterey+  

---

# 📜 Licença

MIT © 2026 Nexus Core Company (Fictícia) / Galiard  

Este projeto é uma obra de ficção interativa.  
Qualquer semelhança com sistemas corporativos reais é mera coincidência.  

Ou não.

---

# 🤝 Contribua

Pull requests e issues são bem-vindos.

Sugestões para:

- Novos comandos  
- Temas visuais  
- Melhorias de segurança  
- Expansão da imersão narrativa  

---

## ⚠️ This tool is intended for personal and educational use. Not recommended for high-risk or enterprise environments.
