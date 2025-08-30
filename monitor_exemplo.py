#!/usr/bin/env python3
"""
Exemplo de Monitoramento Contínuo
Demonstra como usar o FileOrganizer em modo de monitoramento.
"""

import time
import threading
from pathlib import Path
from file_organizer import FileOrganizer


def exemplo_monitoramento():
    """Exemplo de como usar o monitoramento contínuo."""
    print("🔄 EXEMPLO DE MONITORAMENTO CONTÍNUO")
    print("=" * 50)
    
    # Criar diretório temporário para demonstração
    import tempfile
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        print(f"📁 Diretório monitorado: {temp_path}")
        print("⏱️  O script verificará novos arquivos a cada 10 segundos")
        print("🛑 Pressione Ctrl+C para parar o monitoramento")
        print()
        
        # Criar organizador
        organizer = FileOrganizer(str(temp_path))
        
        # Função para adicionar arquivos periodicamente (simulação)
        def adicionar_arquivos():
            arquivos_teste = [
                "documento1.pdf",
                "imagem1.jpg", 
                "video1.mp4",
                "musica1.mp3",
                "codigo1.py"
            ]
            
            for i, arquivo in enumerate(arquivos_teste):
                time.sleep(15)  # Aguardar 15 segundos
                arquivo_path = temp_path / arquivo
                with open(arquivo_path, 'w') as f:
                    f.write(f"Conteúdo de {arquivo}")
                print(f"📄 Arquivo adicionado: {arquivo}")
        
        # Iniciar thread para adicionar arquivos
        thread_arquivos = threading.Thread(target=adicionar_arquivos, daemon=True)
        thread_arquivos.start()
        
        try:
            # Iniciar monitoramento (intervalo de 10 segundos)
            print("🚀 Iniciando monitoramento...")
            organizer.monitor_directory(interval=10)
            
        except KeyboardInterrupt:
            print("\n⏹️  Monitoramento interrompido pelo usuário")
            print("✅ Script finalizado com sucesso!")


def exemplo_monitoramento_simples():
    """Exemplo mais simples de monitoramento."""
    print("\n📋 EXEMPLO SIMPLES DE MONITORAMENTO")
    print("=" * 40)
    
    print("Para monitorar sua pasta Downloads continuamente:")
    print()
    print("1. Abra o terminal/prompt de comando")
    print("2. Navegue até a pasta do script")
    print("3. Execute o comando:")
    print()
    print("   python file_organizer.py Downloads --monitor")
    print()
    print("4. O script verificará novos arquivos a cada 60 segundos")
    print("5. Pressione Ctrl+C para parar")
    print()
    print("💡 Dica: Use --interval para alterar o intervalo:")
    print("   python file_organizer.py Downloads --monitor --interval 30")


def main():
    """Função principal."""
    print("🎯 EXEMPLOS DE MONITORAMENTO")
    print("=" * 30)
    
    # Exemplo simples
    exemplo_monitoramento_simples()
    
    # Perguntar se quer executar o exemplo interativo
    print("\n" + "=" * 50)
    resposta = input("Deseja executar o exemplo interativo de monitoramento? (s/n): ")
    
    if resposta.lower() in ['s', 'sim', 'y', 'yes']:
        exemplo_monitoramento()
    else:
        print("✅ Exemplo finalizado. Use os comandos mostrados acima para monitorar suas pastas!")


if __name__ == "__main__":
    main()

