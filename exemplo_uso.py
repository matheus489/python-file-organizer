#!/usr/bin/env python3
"""
Exemplo de uso do Script de Organização de Arquivos
Demonstra como usar o FileOrganizer programaticamente.
"""

import os
import tempfile
from pathlib import Path
from file_organizer import FileOrganizer


def criar_arquivos_teste(diretorio: Path):
    """Cria arquivos de teste para demonstrar a organização."""
    arquivos_teste = [
        "documento.pdf",
        "planilha.xlsx",
        "imagem.jpg",
        "video.mp4",
        "musica.mp3",
        "arquivo.zip",
        "script.py",
        "codigo.js",
        "fonte.ttf",
        "apresentacao.pptx"
    ]
    
    print(f"Criando arquivos de teste em: {diretorio}")
    
    for arquivo in arquivos_teste:
        arquivo_path = diretorio / arquivo
        with open(arquivo_path, 'w') as f:
            f.write(f"Conteúdo de teste para {arquivo}")
        print(f"  Criado: {arquivo}")


def exemplo_basico():
    """Exemplo básico de uso do organizador."""
    print("=== EXEMPLO BÁSICO ===")
    
    # Criar diretório temporário para teste
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        # Criar arquivos de teste
        criar_arquivos_teste(temp_path)
        
        # Criar organizador
        organizer = FileOrganizer(str(temp_path))
        
        # Organizar arquivos
        print("\nOrganizando arquivos...")
        stats = organizer.organize_files()
        
        # Mostrar resultados
        print(f"\nResultados:")
        print(f"  Total de arquivos: {stats['total_files']}")
        print(f"  Movidos: {stats['moved_files']}")
        print(f"  Pulados: {stats['skipped_files']}")
        print(f"  Erros: {stats['errors']}")
        
        # Mostrar estrutura final
        print(f"\nEstrutura final:")
        for item in temp_path.iterdir():
            if item.is_dir():
                print(f"  📁 {item.name}/")
                for subitem in item.iterdir():
                    print(f"    📄 {subitem.name}")


def exemplo_configuracao_personalizada():
    """Exemplo com configuração personalizada."""
    print("\n=== EXEMPLO COM CONFIGURAÇÃO PERSONALIZADA ===")
    
    # Configuração personalizada
    config_personalizada = {
        "source_directory": "temp",
        "extensions_mapping": {
            "Documentos_Importantes": [".pdf", ".doc", ".docx"],
            "Multimidia": [".jpg", ".mp4", ".mp3"],
            "Desenvolvimento": [".py", ".js", ".html"],
            "Outros": []
        },
        "log_file": "exemplo.log",
        "create_directories": True,
        "move_duplicates": True,
        "backup_before_move": False
    }
    
    # Salvar configuração temporária
    config_file = "config_exemplo.json"
    import json
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config_personalizada, f, indent=4)
    
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Criar arquivos de teste
            criar_arquivos_teste(temp_path)
            
            # Criar organizador com configuração personalizada
            organizer = FileOrganizer(str(temp_path), config_file)
            
            # Organizar arquivos
            print("Organizando com configuração personalizada...")
            stats = organizer.organize_files()
            
            print(f"\nResultados:")
            print(f"  Total de arquivos: {stats['total_files']}")
            print(f"  Movidos: {stats['moved_files']}")
            
            # Mostrar estrutura final
            print(f"\nEstrutura final (configuração personalizada):")
            for item in temp_path.iterdir():
                if item.is_dir():
                    print(f"  📁 {item.name}/")
                    for subitem in item.iterdir():
                        print(f"    📄 {subitem.name}")
    
    finally:
        # Limpar arquivo de configuração temporário
        if os.path.exists(config_file):
            os.remove(config_file)


def exemplo_dry_run():
    """Exemplo usando modo dry-run (simulação)."""
    print("\n=== EXEMPLO DRY-RUN (SIMULAÇÃO) ===")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        # Criar alguns arquivos de teste
        arquivos = ["teste.pdf", "imagem.png", "codigo.py"]
        for arquivo in arquivos:
            arquivo_path = temp_path / arquivo
            with open(arquivo_path, 'w') as f:
                f.write(f"Conteúdo de {arquivo}")
        
        # Criar organizador
        organizer = FileOrganizer(str(temp_path))
        
        # Simular organização (dry-run)
        print("Simulando organização (sem mover arquivos)...")
        stats = organizer.organize_files(dry_run=True)
        
        print(f"\nSimulação concluída:")
        print(f"  Total de arquivos: {stats['total_files']}")
        print(f"  Que seriam movidos: {stats['moved_files']}")
        
        # Verificar que arquivos não foram movidos
        print(f"\nArquivos ainda no diretório original:")
        for item in temp_path.iterdir():
            if item.is_file():
                print(f"  📄 {item.name}")


def main():
    """Função principal do exemplo."""
    print("🎯 EXEMPLOS DE USO DO SCRIPT DE ORGANIZAÇÃO DE ARQUIVOS")
    print("=" * 60)
    
    try:
        # Exemplo básico
        exemplo_basico()
        
        # Exemplo com configuração personalizada
        exemplo_configuracao_personalizada()
        
        # Exemplo dry-run
        exemplo_dry_run()
        
        print("\n✅ Todos os exemplos executados com sucesso!")
        print("\n💡 Dicas:")
        print("  - Use --dry-run para testar antes de executar")
        print("  - Personalize o config.json para suas necessidades")
        print("  - Use --monitor para organização automática contínua")
        
    except Exception as e:
        print(f"\n❌ Erro durante execução: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

