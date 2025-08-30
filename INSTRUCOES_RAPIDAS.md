# 🚀 Instruções Rápidas - Script de Organização de Arquivos

## ⚡ Uso Básico

### 1. Organizar uma pasta uma vez:
```bash
python file_organizer.py Downloads
```

### 2. Testar antes de executar (simulação):
```bash
python file_organizer.py Downloads --dry-run
```

### 3. Monitorar pasta continuamente:
```bash
python file_organizer.py Downloads --monitor
```

### 4. Monitorar com intervalo personalizado:
```bash
python file_organizer.py Downloads --monitor --interval 30
```

## 📁 Categorias Criadas

O script criará automaticamente estas pastas:
- **Imagens** (.jpg, .png, .gif, etc.)
- **Documentos** (.pdf, .doc, .txt, etc.)
- **Planilhas** (.xls, .xlsx, .csv, etc.)
- **Apresentações** (.ppt, .pptx, etc.)
- **Vídeos** (.mp4, .avi, .mov, etc.)
- **Músicas** (.mp3, .wav, .flac, etc.)
- **Arquivos_Compactados** (.zip, .rar, .7z, etc.)
- **Executáveis** (.exe, .msi, .dmg, etc.)
- **Código** (.py, .js, .html, .css, etc.)
- **Fontes** (.ttf, .otf, .woff, etc.)

## ⚙️ Personalização

### Editar configurações:
1. Abra o arquivo `config.json`
2. Modifique as extensões ou adicione novas categorias
3. Salve o arquivo

### Exemplo de configuração personalizada:
```json
{
    "extensions_mapping": {
        "Minha_Categoria": [".ext1", ".ext2"],
        "Outros": []
    }
}
```

## 📝 Logs

- **Arquivo de log**: `file_organizer.log`
- **Console**: Logs também aparecem no terminal
- **Informações**: Arquivos movidos, erros, estatísticas

## 🔒 Segurança

- ✅ **Modo simulação**: Use `--dry-run` para testar
- ✅ **Logs detalhados**: Rastreamento completo
- ✅ **Tratamento de duplicatas**: Renomeia automaticamente
- ✅ **Backup opcional**: Configurável no `config.json`

## 🆘 Comandos de Ajuda

```bash
# Ver todas as opções
python file_organizer.py --help

# Exemplos de uso
python file_organizer.py Downloads --config minha_config.json
python file_organizer.py "C:\Users\Usuario\Desktop" --dry-run
```

## 🎯 Exemplos Práticos

### Organizar Downloads:
```bash
python file_organizer.py Downloads
```

### Monitorar Desktop:
```bash
python file_organizer.py Desktop --monitor --interval 120
```

### Testar em pasta específica:
```bash
python file_organizer.py "C:\MinhaPasta" --dry-run
```

## ⚠️ Dicas Importantes

1. **Sempre teste primeiro** com `--dry-run`
2. **Verifique as permissões** da pasta
3. **Faça backup** de arquivos importantes
4. **Use monitoramento** para organização automática
5. **Personalize** o `config.json` para suas necessidades

---

**📖 Para instruções completas, consulte o arquivo `README.md`**

