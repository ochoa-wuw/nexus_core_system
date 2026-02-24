# 🔒 NEXUS CORE SYSTEM
### *Retro Sci-Fi Terminal Encryption System*

![Version](https://img.shields.io/badge/version-1.5.0-brightgreen)
![Python](https://img.shields.io/badge/python-3.6+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20|%20Linux%20|%20macOS-lightgrey)

---
<img width="640" height="284" alt="nexus_core" src="https://github.com/user-attachments/assets/d6fb9ada-fa83-4879-b286-cb4fc373de32" />
                                                                                                                                                                                                                                                 
## 🎭 *"Don't trust backups. Trust Nexus Core."*

**NEXUS CORE** é um sistema de criptografia de arquivos com interface de terminal retrô, inspirado nos mainframes corporativos dos anos 80/90. Cada sessão é uma experiência imersiva que combina segurança real com estética cyberpunk.

---

## ✨ **CARACTERÍSTICAS**

| Categoria | Descrição |
|-----------|-----------|
| **🔐 Segurança** | Criptografia Fernet + PBKDF2 (200.000 iterações) |
| **📂 Compartimentos** | `critical/` (protegido) e `public/` (geral) |
| **💾 Backups** | ZIP automático antes de operações críticas |
| **📊 Analytics** | Monitoramento de metadados em tempo real |
| **👤 Autenticação** | Hash de senha com salt único |
| **🎨 Interface** | Terminal CRT verde, glitch effects, loading bars |

---

## 🚀 **INSTALAÇÃO RÁPIDA**

### Pré-requisitos
- Python 3.6 ou superior
- Pip (gerenciador de pacotes)

### Passo a passo

```bash
# Clone o repositório
git clone https://github.com/ochoa-wuw/nexus_core_system.git
cd nexus_core_system

# Instale a dependência única
pip install cryptography

# Execute
python main.py
