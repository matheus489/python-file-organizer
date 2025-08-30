# Script de Organização de Arquivos

Um script em Python que monitora uma pasta e move arquivos para subpastas organizadas com base em suas extensões.

## 🚀 Funcionalidades

- **Organização Automática**: Move arquivos para pastas categorizadas por extensão
- **Configuração Flexível**: Arquivo JSON para personalizar regras de organização
- **Sistema de Logging**: Registra todas as operações realizadas
- **Modo Simulação**: Teste as operações sem mover arquivos
- **Monitoramento Contínuo**: Mantém a pasta organizada automaticamente
- **Tratamento de Duplicatas**: Renomeia arquivos automaticamente se já existirem
- **Backup Opcional**: Faz backup antes de mover arquivos (configurável)

## 📁 Categorias Padrão

O script organiza arquivos nas seguintes categorias:

- **Imagens**: .jpg, .jpeg, .png, .gif, .bmp, .tiff, .svg, .webp, etc.
- **Documentos**: .pdf, .doc, .docx, .txt, .rtf, .odt, .pages, etc.
- **Planilhas**: .xls, .xlsx, .csv, .ods, .numbers, etc.
- **Apresentações**: .ppt, .pptx, .key, .odp
- **Vídeos**: .mp4, .avi, .mov, .wmv, .flv, .mkv, .webm, etc.
- **Músicas**: .mp3, .wav, .flac, .aac, .ogg, .wma, etc.
- **Arquivos Compactados**: .zip, .rar, .7z, .tar, .gz, etc.
- **Executáveis**: .exe, .msi, .dmg, .pkg, .deb, .rpm, etc.
- **Código**: .py, .js, .html, .css, .java, .cpp, .c, .php, etc.
- **Fontes**: .ttf, .otf, .woff, .woff2, .eot, .fon

## 📋 Pré-requisitos

- Python 3.6 ou superior
- Bibliotecas padrão do Python (não requer instalação adicional)

## 🛠️ Instalação

1. Clone ou baixe os arquivos do projeto
2. Certifique-se de ter Python 3.6+ instalado
3. O script está pronto para uso!

## 📖 Como Usar

### Uso Básico

```bash
# Organizar arquivos na pasta Downloads
python file_organizer.py Downloads

# Organizar arquivos em outra pasta
python file_organizer.py "C:\Users\SeuUsuario\Desktop\Arquivos"
```

### Modo Simulação (Dry Run)

```bash
# Simular a organização sem mover arquivos
python file_organizer.py Downloads --dry-run
```

### Monitoramento Contínuo

```bash
# Monitorar a pasta continuamente (verifica a cada 60 segundos)
python file_organizer.py Downloads --monitor

# Monitorar com intervalo personalizado (30 segundos)
python file_organizer.py Downloads --monitor --interval 30
```

### Arquivo de Configuração Personalizado

```bash
# Usar arquivo de configuração personalizado
python file_organizer.py Downloads --config minha_config.json
```

## ⚙️ Configuração

O arquivo `config.json` permite personalizar o comportamento do script:

### Estrutura do Arquivo de Configuração

```json
{
    "source_directory": "Downloads",
    "extensions_mapping": {
        "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
        "Documentos": [".pdf", ".doc", ".docx", ".txt"],
        "Outros": []
    },
    "log_file": "file_organizer.log",
    "create_directories": true,
    "move_duplicates": true,
    "backup_before_move": false
}
```

### Opções de Configuração

- **source_directory**: Diretório fonte (será sobrescrito pelo argumento da linha de comando)
- **extensions_mapping**: Mapeamento de extensões para categorias
- **log_file**: Nome do arquivo de log
- **create_directories**: Criar diretórios automaticamente (true/false)
- **move_duplicates**: Renomear arquivos duplicados (true/false)
- **backup_before_move**: Fazer backup antes de mover (true/false)

### Personalizando Categorias

Para adicionar uma nova categoria, edite o `config.json`:

```json
{
    "extensions_mapping": {
        "Minha_Categoria": [".ext1", ".ext2", ".ext3"],
        "Outros": []
    }
}
```

## 📝 Logs

O script gera logs detalhados de todas as operações:

- **Arquivo de log**: `file_organizer.log` (configurável)
- **Console**: Logs também aparecem no terminal
- **Informações registradas**:
  - Arquivos movidos
  - Diretórios criados
  - Erros encontrados
  - Estatísticas da organização

### Exemplo de Log

```
2024-01-15 10:30:15 - INFO - Diretório criado: Downloads/Imagens
2024-01-15 10:30:15 - INFO - Arquivo movido: foto.jpg -> Imagens/
2024-01-15 10:30:15 - INFO - Arquivo movido: documento.pdf -> Documentos/
2024-01-15 10:30:15 - INFO - === ESTATÍSTICAS DA ORGANIZAÇÃO ===
2024-01-15 10:30:15 - INFO - Total de arquivos processados: 2
2024-01-15 10:30:15 - INFO - Arquivos movidos: 2
2024-01-15 10:30:15 - INFO - Arquivos pulados: 0
2024-01-15 10:30:15 - INFO - Erros: 0
```

## 🔧 Opções Avançadas

### Argumentos da Linha de Comando

```bash
python file_organizer.py [DIRETÓRIO] [OPÇÕES]

Argumentos:
  DIRETÓRIO              Diretório fonte para organizar

Opções:
  -c, --config CONFIG    Arquivo de configuração JSON (padrão: config.json)
  -d, --dry-run         Simula as operações sem mover arquivos
  -m, --monitor         Monitora o diretório continuamente
  -i, --interval INTERVAL  Intervalo em segundos para monitoramento (padrão: 60)
  -h, --help            Mostra esta mensagem de ajuda
```

### Exemplos de Uso Avançado

```bash
# Organizar com configuração personalizada
python file_organizer.py Downloads --config config_personalizado.json

# Monitorar com intervalo de 2 minutos
python file_organizer.py Downloads --monitor --interval 120

# Simular organização de múltiplas pastas
python file_organizer.py "C:\Downloads" --dry-run
python file_organizer.py "C:\Desktop" --dry-run
```

## 🚨 Tratamento de Erros

O script trata automaticamente:

- **Arquivos duplicados**: Renomeia automaticamente (ex: `arquivo_1.pdf`)
- **Diretórios inexistentes**: Cria automaticamente
- **Permissões**: Registra erros de permissão no log
- **Arquivos corrompidos**: Pula arquivos com problemas
- **Extensões não mapeadas**: Arquivos ficam na pasta original

## 🔒 Segurança

- **Backup opcional**: Pode fazer backup antes de mover arquivos
- **Modo simulação**: Teste antes de executar
- **Logs detalhados**: Rastreamento completo de todas as operações
- **Tratamento de erros**: Não para em caso de erro em um arquivo

## 📊 Estatísticas

O script fornece estatísticas detalhadas:

- Total de arquivos processados
- Arquivos movidos com sucesso
- Arquivos pulados (duplicados, sem extensão mapeada)
- Erros encontrados
- Distribuição por categoria

## 🤝 Contribuindo

Para contribuir com o projeto:

1. Faça um fork do repositório
2. Crie uma branch para sua feature
3. Implemente suas mudanças
4. Teste adequadamente
5. Envie um pull request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 🆘 Suporte

Se encontrar problemas:

1. Verifique se o Python 3.6+ está instalado
2. Confirme se o diretório fonte existe
3. Verifique as permissões de escrita
4. Consulte o arquivo de log para detalhes dos erros
5. Use o modo `--dry-run` para testar antes de executar

## 🔄 Atualizações

Para atualizar o script:

1. Faça backup do seu `config.json` personalizado
2. Baixe a nova versão
3. Restaure suas configurações personalizadas
4. Teste com `--dry-run` antes de usar

---

**Desenvolvido com ❤️ em Python**

